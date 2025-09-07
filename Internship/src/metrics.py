import math
from typing import Dict
import pandas as pd

BRANDS = ["Atomberg", "Havells", "Crompton", "Orient", "Usha", "Panasonic"]

def rank_weight(rank: int) -> float:
    return 1.0 / math.log2(rank + 1)

def visibility(row: Dict) -> float:
    views = row.get("views") or 0
    likes = row.get("likes") or 0
    comments = row.get("comments") or 0
    score = math.log1p(views + 4 * likes + 8 * comments)
    return score * rank_weight(int(row.get("rank", 1)))

def detect_mentions(text: str) -> Dict[str, int]:
    text_l = (text or "").lower()
    hits = {b: 0 for b in BRANDS}
    for b in BRANDS:
        if b.lower() in text_l:
            hits[b] = 1
    return hits

def compute_sov(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["VS"] = df.apply(visibility, axis=1)

    # Combine text safely
    candidate_cols = ["title", "author", "description", "comments"]
    combined = pd.Series([""] * len(df))
    for col in candidate_cols:
        if col in df.columns:
            combined += " " + df[col].fillna("").astype(str)

    df["combined_text"] = combined.str.strip()

    # Expand brand columns
    brand_cols = []
    for b in BRANDS:
        col = f"M_{b}"
        df[col] = df["combined_text"].apply(lambda x: 1 if b.lower() in x.lower() else 0)
        brand_cols.append(col)

    # Dynamically build id_vars (only keep cols that exist)
    possible_id_vars = ["platform", "rank", "url", "title", "author", "VS"]
    id_vars = [col for col in possible_id_vars if col in df.columns]

    # Melt
    melted = df.melt(
        id_vars=id_vars,
        value_vars=brand_cols,
        var_name="brand_col",
        value_name="mention"
    )

    melted["brand"] = melted["brand_col"].str.replace("M_", "", regex=False)
    melted["BS"] = melted["VS"] * melted["mention"]

    # SoV calculation
    denom = melted["BS"].sum() or 1e-9
    sov = (
        melted.groupby("brand")["BS"].sum() / denom
    ).reset_index().rename(columns={"BS": "SoV"})

    return sov.sort_values("SoV", ascending=False)
