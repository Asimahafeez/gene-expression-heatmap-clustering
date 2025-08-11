import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Gene Expression Heatmap", layout="wide")

st.title("🧬 Gene Expression Heatmap Generator")
st.write("""
Upload your **gene expression CSV file**.  
The app will perform **hierarchical clustering** and generate a heatmap.
""")

uploaded_file = st.file_uploader("📂 Upload CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file, index_col=0)
    st.subheader("📊 Preview of Uploaded Data")
    st.dataframe(df.head())

    st.subheader("🔥 Heatmap with Clustering")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.clustermap(df, cmap="viridis", figsize=(8, 8))
    st.pyplot(fig)
else:
    st.info("Please upload a CSV file to continue.")

st.markdown("----")
st.caption("Created for research demonstration purposes.")
