import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Gene Expression Heatmap", layout="wide")

st.title("🧬 Gene Expression Heatmap Generator")
st.write("""
Upload your **gene expression CSV file** or use the sample data below.  
The app will perform **hierarchical clustering** and generate a heatmap.
""")

# Upload
uploaded_file = st.file_uploader("📂 Upload CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file, index_col=0)
else:
    st.info("No file uploaded. Using sample dataset.")
    df = pd.read_csv("sample_data.csv", index_col=0)  # ← sample file path

# Preview
st.subheader("📊 Preview of Data")
st.dataframe(df.head())

# Filter only numeric data
df_numeric = df.select_dtypes(include=[float, int])

if df_numeric.shape[1] < 2:
    st.error("Not enough numeric columns for clustering.")
else:
    st.subheader("🔥 Heatmap with Clustering")
    g = sns.clustermap(df_numeric, cmap="viridis", figsize=(8, 8))
    st.pyplot(g.fig)

st.markdown("----")
st.caption("Created for research demonstration purposes.")
