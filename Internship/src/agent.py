from typing import List, Dict
from .connectors.youtube_connector import search_youtube
from .connectors.google_connector import search_google

CONNECTORS = {
    "youtube": search_youtube,
    "google": search_google,
}

def run_search(platforms: List[str], keywords: List[str], n_youtube: int, n_google: int) -> List[Dict]:
    rows = []
    for plat in platforms:
        fn = CONNECTORS.get(plat)
        if not fn:
            continue
        for kw in keywords:
            max_results = n_youtube if plat == "youtube" else n_google
            for item in fn(kw, max_results=max_results):
                item["keyword"] = kw
                rows.append(item)
    return rows
