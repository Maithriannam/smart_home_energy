import streamlit as st
import threading
from src.device_simulator import simulate_power_draw
import pyttsx3

# Safe voice speak in separate thread
def speak(text):
    def run():
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run).start()

st.set_page_config(page_title="🔌 Device Toggles", layout="wide")
st.title("🔌 Device Toggles – Simulate Usage")

st.markdown("🖱️ Toggle devices to see total simulated power draw.")

devices = {
    "Air Conditioner": [st.toggle("Air Conditioner", value=True), 1.5],
    "Refrigerator": [st.toggle("Refrigerator", value=True), 0.2],
    "Washing Machine": [st.toggle("Washing Machine"), 0.5],
    "Heater": [st.toggle("Heater"), 1.2],
    "Lights": [st.toggle("Lights", value=True), 0.1],
    "TV": [st.toggle("TV"), 0.3],
}

# Calculate simulated power draw
total_kw = simulate_power_draw(devices)

# Display result
st.success(f"⚡ Total Simulated Power Draw: **{total_kw:.2f} kWh**")
speak(f"Total simulated power draw is {total_kw:.2f} kilowatt hours.")
