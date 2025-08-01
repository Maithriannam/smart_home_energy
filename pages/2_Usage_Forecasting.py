import streamlit as st
import pandas as pd
import threading
import pyttsx3
from src.train_forecast_model import train_forecast_model, predict_usage
from src.data_loader import load_energy_data

# 🔊 Voice engine
engine = pyttsx3.init()

def speak(text):
    def run():
        try:
            engine.say(text)
            engine.runAndWait()
        except RuntimeError:
            pass
    threading.Thread(target=run).start()

# 🚀 Page setup
st.set_page_config(page_title="🔮 Usage Forecasting", layout="wide")
st.title("🔮 Usage Forecasting")

# 🔽 Load or upload data
if "df" not in st.session_state:
    uploaded_file = st.file_uploader("📤 Upload Energy CSV", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        st.session_state.df = df
        st.success("✅ File uploaded successfully!")
        speak("Custom file uploaded and ready.")
    else:
        st.info("ℹ️ Using sample dataset below ⬇️")
        df = load_energy_data("data/energy_sample.csv")
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        st.session_state.df = df
        speak("Sample dataset loaded.")

df = st.session_state.df

# 🧠 Train model
model = train_forecast_model(df)
st.success("✅ Forecast model trained successfully.")
speak("Forecast model trained.")

# 🎯 Forecast input
st.subheader("📊 Predict Energy Usage")
hour = st.slider("⏰ Hour of day", 0, 23, key="hour")
day = st.slider("📅 Day of week (0 = Monday)", 0, 6, key="day")
pred = predict_usage(model, hour, day)

# 🔮 Show prediction
st.metric("🔮 Predicted usage (kWh)", f"{pred:.2f}")
speak(f"Predicted usage is {pred:.2f} kilowatt hours.")
