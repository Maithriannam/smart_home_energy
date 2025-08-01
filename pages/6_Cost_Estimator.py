import streamlit as st
import pyttsx3
import pandas as pd
import plotly.express as px

# 🖥️ Page config
st.set_page_config(page_title="💵 Room-wise Cost Estimator", layout="wide")
st.title("💵 Room-wise Device Energy & Cost Estimator")

# 🗣️ Voice Output
def speak(text):
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except RuntimeError:
        pass

# 🔌 Common Device List with Typical Wattages
common_devices = {
    "📺 TV": 120,
    "🌀 Ceiling Fan": 75,
    "❄️ AC": 1500,
    "🌬️ Fan": 60,
    "💡 Light": 40,
    "💻 Laptop": 65,
    "🧊 Refrigerator": 180,
    "🍲 Microwave": 1200,
    "🔌 Mixer": 500,
    "🧺 Washing Machine": 500,
    "🔥 Heater": 2000,
    "🧼 Iron Box": 1000,
    "🛠️ Custom": 100
}

# 💰 Energy Cost Input
st.subheader("🛠️ Configure Unit Energy Price")
unit_price = st.number_input("💸 Enter cost per kWh (₹)", min_value=0.0, value=6.5, step=0.1)

# 🏠 Room Setup
st.subheader("🏠 Add Rooms and Devices")

rooms = {
    "🛋️ Living Room": ["📺 TV", "🌀 Ceiling Fan", "❄️ AC"],
    "🛏️ Bedroom": ["🌬️ Fan", "💡 Light", "💻 Laptop"],
    "🍽️ Kitchen": ["🧊 Refrigerator", "🍲 Microwave", "🔌 Mixer"],
    "🧩 Custom Room": []
}

device_inputs = {}

for room, default_devices in rooms.items():
    with st.expander(f"📍 {room}"):
        num_devices = st.number_input(
            f"🔢 How many devices in {room}?",
            min_value=0, max_value=10, key=room
        )
        for i in range(num_devices):
            selected_device = st.selectbox(
                f"🔌 Select Device {i+1}",
                list(common_devices.keys()),
                index=i if i < len(default_devices) else 0,
                key=f"{room}_select_{i}"
            )

            default_wattage = common_devices[selected_device]
            wattage = st.number_input(
                f"⚡ {selected_device} wattage (W)",
                min_value=1,
                max_value=5000,
                value=default_wattage,
                step=10,
                key=f"{room}_watt_{i}"
            )

            usage_hours = st.number_input(
                f"⏱️ {selected_device} usage per day (hrs)",
                min_value=0.0,
                max_value=24.0,
                value=4.0,
                step=0.5,
                key=f"{room}_hours_{i}"
            )

            device_inputs[f"{room}_{i}"] = {
                "device": selected_device,
                "wattage": wattage,
                "hours": usage_hours
            }

# 📊 Energy & Cost Breakdown
st.subheader("📊 Energy Consumption & Cost Breakdown")

results = []
total_kwh = 0

for device_id, info in device_inputs.items():
    kwh = (info["wattage"] * info["hours"]) / 1000
    cost = kwh * unit_price
    total_kwh += kwh
    results.append({
        "🔌 Device": info["device"],
        "⚡ Wattage (W)": info["wattage"],
        "⏱️ Usage (hrs)": info["hours"],
        "🔋 Energy (kWh)": round(kwh, 2),
        "💰 Cost (₹)": round(cost, 2)
    })

# 📈 Display Results
if results:
    df = pd.DataFrame(results)
    st.dataframe(df)

    st.success(f"🔋 Total Daily Energy Usage: **{total_kwh:.2f} kWh**")
    st.success(f"💰 Total Estimated Daily Cost: **₹ {total_kwh * unit_price:.2f}**")
    speak(f"Total daily cost is {total_kwh * unit_price:.2f} rupees for all your devices.")

    # Bar Chart
    st.subheader("📈 Daily Energy Usage per Device (kWh)")
    fig = px.bar(
        df,
        x="🔌 Device",
        y="🔋 Energy (kWh)",
        text="🔋 Energy (kWh)",
        color="🔋 Energy (kWh)",
        color_continuous_scale="YlOrRd",
        title="📊 Device-wise Daily Energy Consumption"
    )
    fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
    fig.update_layout(
        xaxis_title="🔌 Device",
        yaxis_title="🔋 Energy (kWh)",
        height=500
    )
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("ℹ️ Add some devices above to see the estimation.")
