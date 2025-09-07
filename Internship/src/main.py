import argparse, os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
from .config import RunConfig
from .agent import run_search
from .metrics import compute_sov

def parse_args():
    ap = argparse.ArgumentParser()
    ap.add_argument("--keywords", type=str, required=True, help="comma-separated")
    ap.add_argument("--platforms", type=str, default="youtube,google")
    ap.add_argument("--n_youtube", type=int, default=50)
    ap.add_argument("--n_google", type=int, default=30)
    ap.add_argument("--out", type=str, default="data/run.sqlite")
    return ap.parse_args()

def main():
    load_dotenv()
    args = parse_args()
    cfg = RunConfig(
    platforms=args.platforms.split(","),
    keywords=[kw.strip() for kw in args.keywords.split(",")],
    n_youtube=args.n_youtube,
    n_google=args.n_google,
    out=args.out,
)

    rows = run_search(cfg.platforms, cfg.keywords, cfg.n_youtube, cfg.n_google)
    df = pd.DataFrame(rows)
    os.makedirs("data", exist_ok=True)
    engine = create_engine(f"sqlite:///{args.out}")
    df.to_sql("items", con=engine, if_exists="replace", index=False)
    # Compute simple SoV on titles/authors (placeholder); extend with descriptions + comments
    sov = compute_sov(df)
    sov.to_sql("sov", con=engine, if_exists="replace", index=False)
    df.to_csv("data/items.csv", index=False)
    sov.to_csv("data/sov.csv", index=False)
    print("Saved:", args.out, "and CSVs in data/")

if __name__ == "__main__":
    main()
