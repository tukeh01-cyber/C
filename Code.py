import streamlit as st
import kagglehub
import pandas as pd
import os

# --- Streamlit page setup ---
st.set_page_config(page_title="BMW Sales Data Explorer", page_icon="🚗", layout="wide")
st.title("🚗 BMW Worldwide Sales Records (2010–2024)")

# --- Kaggle authentication from Streamlit secrets ---
# (Set your Kaggle credentials under 'Secrets' in Streamlit Cloud)
os.environ["KAGGLE_USERNAME"] = st.secrets["KAGGLE"]["username"]
os.environ["KAGGLE_KEY"] = st.secrets["KAGGLE"]["key"]

st.info("Downloading dataset from Kaggle... This may take a moment on first run.")

# --- Download dataset ---
path = kagglehub.dataset_download("ahmadrazakashif/bmw-worldwide-sales-records-20102024")

# --- List available files ---
files = os.listdir(path)
st.write("📁 Files in dataset:", files)

# --- Try to load first CSV automatically ---
csv_files = [f for f in files if f.endswith(".csv")]

if len(csv_files) == 0:
    st.error("No CSV files found in this dataset.")
else:
    selected_file = st.selectbox("Select a file to preview", csv_files)
    file_path = os.path.join(path, selected_file)

    # Load the data
    df = pd.read_csv(file_path)

    st.success(f"Loaded **{selected_file}** successfully!")

    # --- Display DataFrame ---
    st.subheader("📊 Data Preview")
    st.dataframe(df.head(20))

    # --- Optional simple stats ---
    st.subheader("📈 Summary Statistics")
    st.write(df.describe(include="all"))

    # --- Optional filter example ---
    with st.expander("🔍 Filter by Country"):
        if "Country" in df.columns:
            countries = df["Country"].dropna().unique()
            choice = st.multiselect("Choose countries:", countries)
            if choice:
                st.dataframe(df[df["Country"].isin(choice)].head(50))
        else:
            st.warning("No 'Country' column found in this dataset.")
