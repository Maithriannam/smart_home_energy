import streamlit as st
import pandas as pd
from src.data_loader import load_energy_data
import pyttsx3
engine = pyttsx3.init()

st.title("🧠 NLP Energy Assistant")

df = load_energy_data("data/energy_sample.csv")

# Extracting features
df['hour'] = df['timestamp'].dt.hour
df['day'] = df['timestamp'].dt.day_name()
df['date'] = df['timestamp'].dt.date

# Simple rule-based Q&A
question = st.text_input("Ask something about your energy usage:")

if question:
    q = question.lower()

    if "highest usage" in q or "peak" in q:
        peak_day = df.groupby('date')['consumption'].sum().idxmax()
        peak_val = df.groupby('date')['consumption'].sum().max()
        st.success(f"📅 Highest usage was on **{peak_day}** with **{peak_val:.2f} kWh**")
    
    elif "lowest usage" in q or "minimum" in q:
        low_day = df.groupby('date')['consumption'].sum().idxmin()
        low_val = df.groupby('date')['consumption'].sum().min()
        st.success(f"📉 Lowest usage was on **{low_day}** with **{low_val:.2f} kWh**")

    elif "most power" in q or "high hour" in q or "hour highest" in q:
        peak_hour = df.groupby('hour')['consumption'].mean().idxmax()
        st.success(f"⏰ Hour with highest average usage: **{peak_hour}:00**")

    elif "average" in q:
        avg = df['consumption'].mean()
        st.info(f"📊 Your average consumption is **{avg:.2f} kWh**")

    else:
        st.warning("❓ I couldn't understand that. Try asking about: highest usage, average usage, peak hour, etc.")
