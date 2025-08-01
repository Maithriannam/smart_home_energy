import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import pyttsx3
import threading
from datetime import datetime

st.set_page_config(page_title="📊 Mini Energy Dashboard", layout="wide")
st.title("📊 Smart Home Mini Dashboard & ⚠️ Alerts")

# 🗣️ Voice function
def speak(text):
    def run():
        try:
            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
        except:
            pass
    threading.Thread(target=run).start()

# 📥 Load data
@st.cache_data
def load_data():
    df = pd.read_csv("data/energy_sample.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["date"] = df["timestamp"].dt.date
    df["hour"] = df["timestamp"].dt.hour
    return df

df = load_data()
daily = df.groupby("date")["consumption"].sum().reset_index()
device_summary = df.groupby("application")["consumption"].sum().reset_index()
hourly = df.groupby(["date", "hour"])["consumption"].sum().reset_index()

# ────────────────────────────────────────
# 🧊 Dashboard Cards
today = datetime.now().date()
today_usage = daily[daily["date"] == today]["consumption"].sum()

col1, col2, col3 = st.columns(3)
col1.metric("📅 Today", f"{today}")
col2.metric("⚡ Today's Usage", f"{today_usage:.2f} kWh")
col3.metric("💰 Est. Cost", f"₹ {today_usage * 6.5:.2f}")

# ────────────────────────────────────────
# 🔹 Daily Bar + Pie Side by Side
col4, col5 = st.columns(2)

with col4:
    st.subheader("📊 Daily Usage (Bar)")
    fig1, ax1 = plt.subplots(figsize=(5,3))
    ax1.bar(daily["date"], daily["consumption"], color="skyblue")
    ax1.set_ylabel("kWh")
    st.pyplot(fig1)

with col5:
    st.subheader("🥧 Usage by Device")
    fig2, ax2 = plt.subplots(figsize=(4,4))
    ax2.pie(device_summary["consumption"], labels=device_summary["application"], autopct="%1.1f%%", startangle=140)
    ax2.axis("equal")
    st.pyplot(fig2)

# ────────────────────────────────────────
# 🔻 Line + Area Trend Side by Side
col6, col7 = st.columns(2)

with col6:
    st.subheader("📈 Trend (Line)")
    fig3, ax3 = plt.subplots(figsize=(5,3))
    ax3.plot(daily["date"], daily["consumption"], marker='o', color='green')
    ax3.set_ylabel("kWh")
    st.pyplot(fig3)

with col7:
    st.subheader("⏱️ Hourly Trend")
    sel_date = st.selectbox("Select Date", sorted(df["date"].unique(), reverse=True), index=0)
    hourly_day = hourly[hourly["date"] == sel_date]
    fig4, ax4 = plt.subplots(figsize=(5,3))
    ax4.fill_between(hourly_day["hour"], hourly_day["consumption"], color="purple", alpha=0.6)
    ax4.set_xlabel("Hour")
    ax4.set_ylabel("kWh")
    st.pyplot(fig4)

