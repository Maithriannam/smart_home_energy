import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import pyttsx3
from src.data_loader import load_energy_data

# 🗣️ Initialize TTS engine
engine = pyttsx3.init()
def speak(text): engine.say(text); engine.runAndWait()

st.set_page_config(page_title="📈 Usage Trends", layout="wide")
st.title("📈 Energy Usage Trends")

# Load & preprocess data
df = load_energy_data("data/energy_sample.csv")
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['date'] = df['timestamp'].dt.date
df['week'] = df['timestamp'].dt.isocalendar().week
df['month'] = df['timestamp'].dt.month_name()

# 📅 Filter by date range
min_date, max_date = df['date'].min(), df['date'].max()
date_range = st.date_input("Select Date Range", (min_date, max_date), min_value=min_date, max_value=max_date)
filtered_df = df[(df['date'] >= date_range[0]) & (df['date'] <= date_range[1])]

# 📊 Trend type selection
trend_type = st.radio("View Trend By", ["Daily", "Weekly", "Monthly"], horizontal=True)

if trend_type == "Daily":
    usage_data = filtered_df.groupby('date')['consumption'].sum()
elif trend_type == "Weekly":
    usage_data = filtered_df.groupby('week')['consumption'].sum()
    usage_data.index = [f"Week {int(w)}" for w in usage_data.index]
else:
    usage_data = filtered_df.groupby('month')['consumption'].sum()

# 📈 Plot
st.line_chart(usage_data)

# 🗒️ Summary stats
top_days = filtered_df.groupby('date')['consumption'].sum().sort_values(ascending=False).head(5)
low_days = filtered_df.groupby('date')['consumption'].sum().sort_values().head(5)

st.subheader("🔺 Top 5 Highest Usage Days")
st.dataframe(top_days.rename("kWh"))

st.subheader("🔻 Top 5 Lowest Usage Days")
st.dataframe(low_days.rename("kWh"))

# 🔊 Voice summary
summary = f"Here is your {trend_type.lower()} usage trend from {date_range[0]} to {date_range[1]}."
st.success(summary)
speak(summary)

# 💾 Download CSV
csv = usage_data.reset_index().rename(columns={"index": trend_type, "consumption": "kWh"})
csv_data = csv.to_csv(index=False).encode('utf-8')
st.download_button("📥 Download Trend Data", data=csv_data, file_name="usage_trends.csv", mime='text/csv')

