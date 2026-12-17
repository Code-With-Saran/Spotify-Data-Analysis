# this is execute to load multi tracks to your my sql database
import re
from spotipy.oauth2 import SpotifyClientCredentials
import spotipy
import mysql.connector

# set up client credentilas
sp=spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id="02421f6d02azsd", # replace with your client id
    client_secret="e8d0fehvytce" #replace with your secret id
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

# read track urls from file
file_path="4_track_urls.txt"
with open(file_path, 'r') as file:
    track_urls=file.readlines()


# process the every urls
for track_url in track_urls:
    track_url=track_url.strip() # remove the space
    try:
        #extract track ID from url
        track_id=re.search(r'track/([a-zA-Z0-9]+)',track_url).group(1)

        #fetch track details from spotify API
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

        print(f"Inserted '{track_data['track name']}' by {track_data['artist']} inserted into database")
    except Exception as e:
        print(f"error processing the urls:{track_url}, error:{e}")


# Close the connection
cursor.close()
connection.close()

print("All tracks have been processed and inserted into the database")
