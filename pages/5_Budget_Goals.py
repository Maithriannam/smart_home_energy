import streamlit as st
import pandas as pd
import threading
from src.data_loader import load_energy_data
import pyttsx3
import threading

# ✅ Singleton engine initialization
engine = pyttsx3.init()

def speak(text):
    def run():
        try:
            engine.say(text)
            engine.runAndWait()
        except RuntimeError:
            pass  # Handles the 'run loop already started' error
    threading.Thread(target=run).start()



st.set_page_config(page_title="🎯 Budget Goals", layout="wide")
st.title("🎯 Budget Goals")

# 📊 Load and preprocess data
df = load_energy_data("data/energy_sample.csv")
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['date'] = df['timestamp'].dt.date

daily_total = df.groupby('date')['consumption'].sum()
budget = st.number_input("Enter Daily Energy Budget (kWh)", min_value=0.0, value=10.0)

# 🔎 Budget check
over = daily_total[daily_total > budget]
under = daily_total[daily_total <= budget]

st.subheader("📈 Daily Energy Consumption")
st.bar_chart(daily_total)

# 💬 Voice alert
if not over.empty:
    st.warning(f"⚠️ You exceeded the budget on {len(over)} days!")
    speak(f"You exceeded your energy budget on {len(over)} days.")
else:
    st.success("✅ You stayed within the budget every day.")
    speak("Great job. You're within your energy budget every day.")

