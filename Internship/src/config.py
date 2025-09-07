from dotenv import load_dotenv
import os
from dataclasses import dataclass

# Load .env from project root
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))

@dataclass
class RunConfig:
    platforms: list
    keywords: list
    n_youtube: int
    n_google: int
    out: str

    # API keys automatically loaded from .env
    youtube_api_key: str = os.getenv("YOUTUBE_API_KEY")
    google_api_key: str = os.getenv("GOOGLE_CSE_API_KEY")
    google_cx: str = os.getenv("GOOGLE_CSE_CX")
