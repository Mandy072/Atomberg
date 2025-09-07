from googleapiclient.discovery import build
import os

def search_youtube(query, max_results=20, api_key=None):
    if api_key is None:
        api_key = os.getenv("YOUTUBE_API_KEY")
    if not api_key:
        raise ValueError("Missing YOUTUBE_API_KEY (set it in .env)")

    yt = build("youtube", "v3", developerKey=api_key, cache_discovery=False)

    request = yt.search().list(
        q=query,
        part="snippet",
        type="video",
        maxResults=max_results
    )
    response = request.execute()

    for item in response.get("items", []):
        yield {
            "platform": "youtube",
            "query": query,
            "title": item["snippet"]["title"],
            "channel": item["snippet"]["channelTitle"],
            "videoId": item["id"]["videoId"],
            "description": item["snippet"]["description"],
        }
