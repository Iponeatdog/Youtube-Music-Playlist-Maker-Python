import requests
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic
import os

if not os.path.exists("browser.json"):
    print("browser.json not found.")
    exit()
#
# date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")
date = "2025-05-16"
# URL = f"https://appbrewery.github.io/bakeboard-hot-100/{date}/"
URL = f"https://www.billboard.com/charts/hot-100/{date}/"
header = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:152.0) Gecko/20100101 Firefox/152.0"}
response = requests.get(url=URL, headers=header)

website = response.text

soup = BeautifulSoup(website, "html.parser")
print(soup)
song_names = [tag.getText().strip() for tag in soup.select("h3.a-font-basic")]
print(song_names)

yt = YTMusic('browser.json')
playlists = yt.get_library_playlists()
print(f"Found {len(playlists)} playlists in your library.")

PLAYLIST_NAME = f"{date} Billboard 100"
playlist_id = None
playlists = yt.get_library_playlists(limit=100)
print(playlists)

for p in playlists:
    if p["title"] == PLAYLIST_NAME:
        playlist_id = p["playlistId"]
        break

if playlist_id:
    print("This playlist already exists.")
else:
    playlist_id = yt.create_playlist(
        PLAYLIST_NAME,
        f"Playlist with the hottest songs from {date}",
        privacy_status="PRIVATE",
    )
    print("Playlist created.")

for song in song_names:
    try:
        search_results = yt.search(song, filter="songs", limit=1)
        yt.add_playlist_items(playlist_id, [search_results[0]["videoId"]])
        print(f"Added: {song}")
    except Exception as e:
        print(f"Skipped: {song} | Reason: {e}")