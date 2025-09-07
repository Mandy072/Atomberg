# Atomberg Share of Voice (SoV) Agent — Starter Kit

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Set your keys in .env
cp .env.example .env

# Run (YouTube + Google)
python -m src.main --keywords "smart fan,BLDC fan" --platforms youtube,google --n_youtube 50 --n_google 30 --out data/run1.sqlite
```

## What this does
- Searches selected platforms for the given keywords.
- Pulls top N items per platform + a sample of comments (when supported).
- Detects brand mentions, computes SoV and SoPV metrics.
- Outputs tables to SQLite and a CSV summary in `data/`.

## Notes
- Use official APIs only. Respect ToS and rate limits.
- For Instagram/X, plug official API connectors before enabling.
