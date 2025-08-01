import streamlit as st
import pandas as pd
from src.data_loader import load_energy_data
import pyttsx3

# 🗣️ TTS Engine
def speak(text):
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except RuntimeError:
        pass

# Page Config
st.set_page_config(page_title="💡 Recommendations", layout="wide")
st.title("💡 Smart Energy Recommendations")

# Load data
df = load_energy_data("data/energy_sample.csv")
df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
df.dropna(inplace=True)

# User threshold
threshold = st.slider("Set Inefficiency Threshold (kWh)", 0.5, 5.0, 1.5, 0.1)

# Grouping by application & hour
df['hour'] = df['timestamp'].dt.hour
grouped = df[df['consumption'] > threshold].groupby(['application', 'hour']).size().reset_index(name='count')
grouped = grouped.sort_values(by='count', ascending=False)

# Recommendations Logic
st.subheader("📋 Personalized Suggestions")
recommendations = []
spoken = ""

if not grouped.empty:
    top_apps = grouped['application'].unique()
    for app in top_apps:
        peak_hours = grouped[grouped['application'] == app]['hour'].tolist()
        peak_hours_str = ", ".join([f"{h}:00" for h in peak_hours[:3]])  # show top 3 hours
        tip = f"⚠️ You are using too much power on **{app}** around **{peak_hours_str}**. Consider reducing usage or rescheduling."
        st.markdown(tip)
        recommendations.append(tip)
        spoken += f"{app} around {peak_hours_str}. "

    speak("Recommendations based on your usage: " + spoken)

else:
    st.success("✅ Great job! No inefficient patterns detected.")
    speak("Great job! No inefficiencies found.")
