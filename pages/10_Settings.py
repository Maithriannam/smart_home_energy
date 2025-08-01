import streamlit as st
import pyttsx3
engine = pyttsx3.init()

st.title("⚙️ App Settings")

st.subheader("📅 Date & Time Format")
date_format = st.selectbox("Choose date format:", ["YYYY-MM-DD", "DD-MM-YYYY", "MM/DD/YYYY"])

st.subheader("🎯 Forecast Model Settings")
model_type = st.radio("Select forecasting model:", ["Linear Regression", "Random Forest (Coming Soon)"])

st.subheader("🌐 Theme")
theme = st.radio("Choose theme:", ["Light", "Dark"], index=0)

st.subheader("🔔 Notifications")
notifications = st.toggle("Enable Alerts for High Consumption", value=True)

st.success("✅ Settings updated! (Note: These settings are not persisted yet)")


