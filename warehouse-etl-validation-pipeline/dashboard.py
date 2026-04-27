import pandas as pd
import streamlit as st

# Load cleaned data
df = pd.read_csv("data/processed/warehouse_events_clean.csv")

st.title("Warehouse ETL Validation Dashboard")

# Metrics
st.metric("Total Rows", len(df))
st.metric("Invalid Event Types", (df["event_type"] == "invalid_event").sum())
st.metric("Invalid Timestamps", df["timestamp"].isna().sum())

# Charts
st.subheader("Event Type Counts")
st.bar_chart(df["event_type"].value_counts())

st.subheader("Status Counts")
st.bar_chart(df["status"].value_counts())

# Table
st.subheader("Processed Data")
st.dataframe(df)