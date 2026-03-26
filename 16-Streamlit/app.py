import streamlit as st 
import pandas as pd
import numpy as np 
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="CSV Data Exploror", layout="wide")
# Title
st.title("📊 CSV Data Explorer")
st.markdown("Upload a CSV file to explore your data with filtering, stats, and plots.")

#file uploader 
uploaded_file = st.file_uploader ("upload your file", type= "CSV")
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    
    st.subheader("raw data")
    st.dataframe(df)
    
    
