import streamlit as st
from src.utils.appliance_state import get_appliance_state, toggle_appliance, estimate_total_power

st.set_page_config(layout="wide")
st.title("🎛 Smart Appliance Control")

st.markdown("💡 Toggle appliances ON/OFF and estimate real-time consumption.")

# Appliance list and dummy wattage
appliances = {
    "Air Conditioner": 1500,
    "Refrigerator": 150,
    "Washing Machine": 500,
    "Lights": 60,
    "Television": 120,
    "Laptop": 100
}

# Display appliance toggles
for name, watts in appliances.items():
    current_state = get_appliance_state(name)
    new_state = st.toggle(f"{name} ({watts}W)", value=current_state)
    toggle_appliance(name, new_state)

# Power Estimation
st.markdown("---")
total_power = estimate_total_power(appliances)
st.success(f"⚡ Total Estimated Active Power: **{total_power} Watts**")
