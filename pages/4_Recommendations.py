import streamlit as st
import pandas as pd
import pyttsx3
import threading
from src.data_loader import load_energy_data

# 🔊 Voice setup
engine = pyttsx3.init()

def speak(text):
    def run():
        try:
            engine.say(text)
            engine.runAndWait()
        except:
            pass
    threading.Thread(target=run).start()

# 📄 Page Configuration
st.set_page_config(page_title="💡 Recommendations", layout="wide")
st.title("💡 Smart Energy Recommendations")

# 📥 Load data
df = load_energy_data("data/energy_sample.csv")
df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
df.dropna(inplace=True)

# 🎚️ User-defined inefficiency threshold
threshold = st.slider("⚡ Set Inefficiency Threshold (kWh)", 0.5, 5.0, 1.5, 0.1)

# 🧠 Grouping by app and hour to detect inefficiency
df['hour'] = df['timestamp'].dt.hour
grouped = df[df['consumption'] > threshold].groupby(['application', 'hour']).size().reset_index(name='count')
grouped = grouped.sort_values(by='count', ascending=False)

# 💡 Recommendations section
st.subheader("📋 Personalized Suggestions")
spoken_text = ""

if not grouped.empty:
    top_apps = grouped['application'].unique()
    for app in top_apps:
        peak_hours = grouped[grouped['application'] == app]['hour'].tolist()
        peak_hours_str = ", ".join([f"{h}:00" for h in peak_hours[:3]])  # top 3 hours
        message = f"⚠️ You are using too much power on **{app}** around **{peak_hours_str}**. Consider reducing usage or rescheduling."
        st.markdown(message)
        spoken_text += f"{app} around {peak_hours_str}. "
    speak("Energy saving suggestions detected for: " + spoken_text)
else:
    st.success("✅ Great job! No inefficient patterns detected.")
    speak("Great job! No inefficiencies found.")
