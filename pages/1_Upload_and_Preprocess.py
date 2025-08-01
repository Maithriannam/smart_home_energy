import streamlit as st
import pandas as pd
import pyttsx3
from src.data_loader import load_energy_data
import threading

# 🔊 Global voice engine (thread-safe)
engine = pyttsx3.init()

def speak(text):
    def run():
        try:
            engine.say(text)
            engine.runAndWait()
        except RuntimeError:
            pass
    threading.Thread(target=run).start()

# 🚀 Page config
st.set_page_config(page_title="📤 Upload & Preprocess", layout="wide")
st.title("📤 Upload & Preprocess Energy Data")

# 📁 Choose how to load data
st.markdown("### 📁 Choose how to load your data")
load_option = st.radio("Select Data Source", ["Use Sample Dataset", "Upload CSV File"], horizontal=True)

df = None

# 📂 Load data based on user selection
if load_option == "Use Sample Dataset":
    df = load_energy_data("data/energy_sample.csv")
    st.success("✅ Sample data loaded!")
    speak("Sample data loaded successfully.")

elif load_option == "Upload CSV File":
    uploaded_file = st.file_uploader("Upload your energy dataset (CSV)", type=["csv"])
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success("✅ File uploaded successfully!")
            speak("Custom file uploaded successfully.")
        except Exception as e:
            st.error(f"❌ Error reading CSV: {e}")
            speak("Error processing the uploaded file.")

# 🧹 Preprocessing
if df is not None:
    if "timestamp" in df.columns and "consumption" in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
        df.dropna(inplace=True)

        st.success("✅ Data preprocessed successfully!")
        speak("Data preprocessed successfully.")

        st.dataframe(df.head())
        st.session_state.df = df  # Store for other pages
    else:
        st.error("❌ Required columns 'timestamp' and 'consumption' not found.")
        speak("The uploaded file does not contain required columns.")
