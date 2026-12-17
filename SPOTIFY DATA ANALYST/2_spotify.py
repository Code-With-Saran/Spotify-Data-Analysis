# first  we need to install required packages

from spotipy.oauth2 import SpotifyClientCredentials
import spotipy
import pandas as pd
import matplotlib.pyplot as plot
import re # re means regex is it in sql concept to extract

# set up client credentilas
sp=spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id="02421485tr9hrt8g746af83df6d02", # replace with your client id
    client_secret="e8d00958t5heug7c896e" #replace with your secret id
))

# full track url (example:yuvan shankar raja tracks)
#track_url="https://open.spotify.com/artist/6AiX12wXdXFoGJ2vk8zBjy"
#track_url="https://open.spotify.com/track/1wVKhymlMQB1mwVmp2KgAn"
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

#display metadata
print(f"\ntarck name:{track_data['track name']}")
print(f"artists:{track_data['artist']}")
print(f"album:{track_data['album']}")
print(f"popularity:{track_data['popularity']}")
print(f"duration:{track_data['duration (minutes)']}")


# covert metadata to dataframe
dataset=pd.DataFrame([track_data])
print(dataset)

# save metadata to csv
dataset.to_csv('sptify_track_data.csv', index=False)

# visualize track data
features=['popularity','duration (minutes)']
values=[track_data['popularity'],track_data['duration (minutes)']]

plot.figure(figsize=(8,5))
plot.bar(features,values,color='skyblue', edgecolor='black')
plot.title(f"track metadata for"{track_data['track name']})
plot.ylabel("values")
plot.show()