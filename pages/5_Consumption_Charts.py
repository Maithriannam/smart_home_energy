import streamlit as st
import pandas as pd
import plotly.express as px
from src.data_loader import load_energy_data

st.title("📊 Energy Consumption Charts")

df = load_energy_data("data/energy_sample.csv")

# Daily Aggregation
df['date'] = df['timestamp'].dt.date
daily_df = df.groupby('date')['consumption'].sum().reset_index()

# Hourly Aggregation
df['hour'] = df['timestamp'].dt.hour
hourly_df = df.groupby('hour')['consumption'].mean().reset_index()

st.subheader("🗓 Daily Total Consumption")
fig1 = px.bar(daily_df, x='date', y='consumption', labels={'consumption': 'kWh'})
st.plotly_chart(fig1, use_container_width=True)

st.subheader("🕒 Average Hourly Consumption")
fig2 = px.line(hourly_df, x='hour', y='consumption', markers=True, labels={'consumption': 'kWh'})
st.plotly_chart(fig2, use_container_width=True)
