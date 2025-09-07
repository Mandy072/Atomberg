import os, requests
from typing import List, Dict

def search_google(query: str, max_results: int = 30) -> List[Dict]:
    key = os.getenv("GOOGLE_CSE_API_KEY")
    cx = os.getenv("GOOGLE_CSE_CX")
    items = []
    start = 1
    rank = 1
    while rank <= max_results:
        params = {"key": key, "cx": cx, "q": query, "start": start}
        resp = requests.get("https://www.googleapis.com/customsearch/v1", params=params).json()
        for it in resp.get("items", []):
            items.append({
                "platform": "google",
                "rank": rank,
                "url": it.get("link"),
                "title": it.get("title"),
                "author": it.get("displayLink"),
                "published_at": None,
                "views": None, "likes": None, "comments": None,
            })
            rank += 1
            if rank > max_results:
                break
        start += 10
        if not resp.get("items"):
            break
    return items
