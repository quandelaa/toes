import os
import yt_dlp
import pathlib
from lyricsgenius import Genius

import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors

scopes = ["https://www.googleapis.com/auth/youtube",
          "https://www.googleapis.com/auth/youtube.force-ssl",
          "https://www.googleapis.com/auth/youtube.readonly",
          "https://www.googleapis.com/auth/youtubepartner"]

def create_dir(path, full_title) -> None:
    full_path = path + full_title

    path = pathlib.Path(full_path).expanduser()
    path.mkdir(parents=True, exist_ok=True)

def get_album_tracks(album) -> tuple:
    genius_token = input("Genius.com token: ")
    
    genius = Genius(genius_token)
    found_albums = genius.search_albums(album, 10)['sections'][0]['hits']

    print()

    for i, hit in enumerate(found_albums):
        print(f"{i+1}. {hit['result']['full_title']}")

    pick = int(input("Which: "))-1
    print()

    album_id = found_albums[pick]['result']['id']
    full_title = found_albums[pick]['result']['full_title']
    raw_tracks = genius.album_tracks(album_id, text_format='plain')['tracks']

    tracks = list()

    for track in raw_tracks:
       tracks.append(track['song']['full_title'])

    return tracks, full_title

def setup_yt_api() -> googleapiclient.discovery.build:
    os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

    api_service_name = "youtube"
    api_version = "v3"
    client_secrets_file = input("Path to client_secrets_file: ")

    print()
    flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
        client_secrets_file, scopes)
    credentials = flow.run_local_server(port=0)
    youtube = googleapiclient.discovery.build(
        api_service_name, api_version, credentials=credentials)

    return youtube

def get_yt_vid_url(youtube, track) -> str:
    request = youtube.search().list(
        part="snippet",
        q=track,
        order="relevance",
        maxResults=4
    )

    response = request.execute()
    videoIds = dict()

    for i, item in enumerate(response['items']):
        if item['id']['kind'] == "youtube#video":
            title = item['snippet']['title']
            videoIds[title] = item['id']['videoId']
            print(f"{i+1}. {title} (https://www.youtube.com/watch?v={videoIds[title]})")

    which = int(input("Which: "))

    return f"https://www.youtube.com/watch?v={videoIds[list(videoIds.keys())[which-1]]}"

def download_track(path, urls) -> None:
    ydl_opts = {
        'format': 'm4a/bestaudio/best',
        "outtmpl": f"{path}%(autonumber)s. %(title)s.%(ext)s",
        'autonumber_size': 2,
        'autonumber-start': 1,
        'quiet': True,
        'no_warnings': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'm4a',
        }]
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download(urls)

def main():
    album = input("Album name: ")
    path = input("Parent path: ")

    tracks, full_title = get_album_tracks(album)
    yt_api = setup_yt_api()

    urls = list()

    for track in tracks:
        print('\n', track)

        url = get_yt_vid_url(yt_api, track)
        print(url)

        urls.append(url)

    print(f"\nDownloading..")
    create_dir(path, full_title)
    download_track(path, urls)

    print("\nAll Fucking Done!")
    print("All Fucking Done!")
    print("All Fucking Done!\n")
