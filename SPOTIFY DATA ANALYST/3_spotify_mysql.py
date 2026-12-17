# u have to create the database befor run this file

# first  we need to install required packages

from spotipy.oauth2 import SpotifyClientCredentials
import spotipy
import pandas as pd
import matplotlib.pyplot as plot
import mysql.connector
import re # re means regex is it in sql concept to extract

# set up client credentilas
sp=spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id="0242146ahbdwdy74ytr874367ufbr7af83df6d02", # replace with your client id
    client_secret="e8d0fe844784erhfery8b7c896abe2e" #replace with your secret id
))

# Mysql database connection 
db_config={
    'host':'localhost',  # change to your mysql host
    'user':'root', # replace with your mysql username
    'password':'223r2r4', # replace with your password
    'database':'spotify_db' # replace with your database name
}

# connect to the database
connection=mysql.connect(**db_config)
cursor=connection.cursor()

#full track url
track_url="https://open.spotify.com/track/3NUPNRGkCsvyJMN6nQZBLM"

# extract the track id directly from url using regex
track_id=re.search(r'track/([a-zA-Z0-9]+)',track_url).group(1)

# fetch track details
track=sp.track(track_id)
print(track)

# exract the meta data
track_data={
    "track name":track["name"],
    "artist":track["artists"][0]["name"],
    "album":track["album"]["name"],
    "popularity":track["popularity"],
    "duration (minutes)":track["duration_ms"]/60000
}

# insert data into mysql
insert_query="""
insert into spotify_tracks(track_name,artist,album,popularity,duration_minutes)
values(%s,%s,%s,%s,%s)"""

cursor.execute(insert_query,(
track_data["track name"],
track_data["artist"],
track_data["album"],
track_data["popularity"],
track_data["duration (minutes)"]))

connection.commit()

print(f"track '{track_data['track name']}' by {track_data['artist']} inserted into database")

# Close the connection
cursor.close()
connection.close()