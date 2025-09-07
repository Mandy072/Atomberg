import os
from dotenv import load_dotenv
import streamlit as st
import pandas as pd
from src.agent import run_search
from src.metrics import compute_sov

# ----------------------------
# Load environment variables
# ----------------------------
load_dotenv()  # loads .env from project root

# Get keys safely
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
GOOGLE_CSE_API_KEY = os.getenv("GOOGLE_CSE_API_KEY")
GOOGLE_CSE_CX = os.getenv("GOOGLE_CSE_CX")

if not YOUTUBE_API_KEY or not GOOGLE_CSE_API_KEY or not GOOGLE_CSE_CX:
    st.error("Missing one or more API keys. Please check your .env file.")
    st.stop()

# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(page_title="Atomberg SoV Dashboard", layout="wide")
st.title("Atomberg Share of Voice Dashboard")

# Sidebar inputs
keywords = st.text_input("Keywords (comma separated)", "smart fan, BLDC fan")
platforms = st.multiselect("Platforms", ["youtube", "google"], default=["youtube"])
n_youtube = st.number_input("Top N YouTube results", 1, 100, 50)
n_google = st.number_input("Top N Google results", 1, 100, 30)

# Run button
if st.button("Run Search"):
    kw_list = [kw.strip() for kw in keywords.split(",")]

    with st.spinner("Fetching search results..."):
        results = run_search(platforms, kw_list, n_youtube, n_google)

        # Convert to DataFrame if needed
        if isinstance(results, list):
            df = pd.DataFrame(results)
        else:
            df = results.copy()

        if df.empty:
            st.warning("No results returned.")
            st.stop()

    st.success("Search completed!")

    # Show top 20 results (safe column access)
    display_cols = [col for col in ["platform","rank","title","url","author"] if col in df.columns]
    st.subheader("Top Results")
    st.dataframe(df[display_cols].head(20))

    # Compute Share of Voice
    try:
        sov = compute_sov(df)
        st.subheader("Share of Voice")
        st.bar_chart(data=sov.set_index("brand")["SoV"])
        st.write("Share of Voice percentages:")
        st.dataframe(sov)
    except Exception as e:
        st.error(f"Error computing SoV: {e}")

    # Optional: export CSV
    os.makedirs("outputs", exist_ok=True)
    csv_file = "outputs/sov_results.csv"
    df.to_csv(csv_file, index=False)
    st.info(f"Results saved to `{csv_file}`")
