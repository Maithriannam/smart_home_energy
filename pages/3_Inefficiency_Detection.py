import streamlit as st
import pandas as pd
from src.data_loader import load_energy_data
from src.optimizer import detect_inefficiency

# 🚨 Inefficiency Detection Page
st.set_page_config(page_title="🚨 Inefficiency Detection", layout="wide")
st.title("🚨 Inefficiency Detection")

# 📊 Load energy data
df = load_energy_data("data/energy_sample.csv")

# 🧹 Preprocess timestamps
df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
df.dropna(subset=['timestamp', 'consumption'], inplace=True)

# 🎚️ User sets inefficiency threshold
threshold = st.slider("Set Consumption Threshold (kWh)", min_value=0.5, max_value=5.0, value=1.5, step=0.1)

# ⚙️ Detect inefficiencies
high_usage_df = detect_inefficiency(df, threshold)

# 📋 Display results
if high_usage_df.empty:
    st.success("✅ No inefficiencies detected!")
else:
    st.warning(f"⚠️ {len(high_usage_df)} inefficiencies found (above {threshold} kWh)!")
    st.dataframe(high_usage_df[['timestamp', 'application', 'consumption']])
    

