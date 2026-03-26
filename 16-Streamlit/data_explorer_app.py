import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="CSV Data Explorer", layout="wide")

# Title
st.title("CSV Data Explorer")
st.markdown("Upload a CSV file to explore your data with filtering, stats, and plots.")

# File uploader
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    # Load the CSV
    df = pd.read_csv(uploaded_file)

    st.subheader("Raw Data")
    st.dataframe(df)

    st.markdown("---")

    # Filter section
    st.subheader("Filter Data")
    filter_col = st.selectbox("Select column to filter by", df.columns)

    if df[filter_col].dtype == "object":
        unique_vals = df[filter_col].unique()
        selected_val = st.selectbox(f"Select value in {filter_col}", unique_vals)
        filtered_df = df[df[filter_col] == selected_val]
    else:
        min_val, max_val = df[filter_col].min(), df[filter_col].max()
        selected_range = st.slider("Select range", float(min_val), float(max_val), (float(min_val), float(max_val)))
        filtered_df = df[df[filter_col].between(*selected_range)]

    st.write("Filtered Data")
    st.dataframe(filtered_df)

    st.markdown("---")

    # Stats section
    st.subheader("Summary Statistics")
    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()

    if numeric_cols:
        selected_stat_col = st.selectbox("Select column for stats", numeric_cols)
        stats = {
            "Mean": np.mean(df[selected_stat_col]),
            "Median": np.median(df[selected_stat_col]),
            "Standard Deviation": np.std(df[selected_stat_col]),
            "Min": np.min(df[selected_stat_col]),
            "Max": np.max(df[selected_stat_col]),
        }
        st.json(stats)
    else:
        st.warning("No numeric columns found for statistics.")

    st.markdown("---")

    # Visualization
    st.subheader("Data Visualization")
    chart_type = st.selectbox("Select chart type", ["Histogram", "Line Chart", "Box Plot"])
    selected_chart_col = st.selectbox("Select column to visualize", numeric_cols)

    fig, ax = plt.subplots()
    if chart_type == "Histogram":
        sns.histplot(df[selected_chart_col], kde=True, ax=ax)
    elif chart_type == "Line Chart":
        ax.plot(df[selected_chart_col])
    elif chart_type == "Box Plot":
        sns.boxplot(x=df[selected_chart_col], ax=ax)

    st.pyplot(fig)
