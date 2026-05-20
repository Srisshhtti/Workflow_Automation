import streamlit as st
import pandas as pd

df = pd.read_csv("data/cleaned_jobs.csv")

st.title("Business Workflow Dashboard")

st.dataframe(df)

st.bar_chart(df['company'].value_counts().head(10))