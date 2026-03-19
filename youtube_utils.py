from googleapiclient.discovery import build
from youtube_transcript_api import YouTubeTranscriptApi

API_KEY = "YOUTUBE_API_KEY"

def search_youtube(query):
    youtube = build("youtube", "v3", developerKey=API_KEY)

    request = youtube.search().list(
        q=query,
        part="snippet",
        type="video",
        maxResults=3
    )
    response = request.execute()

    videos = []
    for item in response["items"]:
        video_id = item["id"]["videoId"]
        title = item["snippet"]["title"]
        videos.append((video_id, title))

    return videos


def get_transcript(video_id):
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        text = " ".join([t["text"] for t in transcript])
        timestamps = [(t["text"], t["start"]) for t in transcript]
        return text, timestamps
    except:
        return "", []
        