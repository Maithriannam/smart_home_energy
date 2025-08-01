import streamlit as st
import pandas as pd
from fpdf import FPDF
from datetime import datetime
import pyttsx3

# 🔊 Voice engine
def speak(text):
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except:
        pass

# 📄 PDF generation function
def create_pdf(dataframe):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Header
    pdf.cell(200, 10, "Smart Home Energy Report", ln=1, align='C')
    pdf.cell(200, 10, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=2, align='C')
    pdf.ln(10)

    # Table headers
    pdf.set_font("Arial", 'B', 11)
    pdf.cell(60, 10, "Date", 1)
    pdf.cell(80, 10, "Consumption (kWh)", 1)
    pdf.ln()

    # Table rows
    pdf.set_font("Arial", size=11)
    for _, row in dataframe.iterrows():
        pdf.cell(60, 10, str(row['date']), 1)
        pdf.cell(80, 10, f"{row['consumption']:.2f}", 1)
        pdf.ln()

    output_path = "energy_report.pdf"
    pdf.output(output_path)
    return output_path

# 🚀 Streamlit App
st.set_page_config(page_title="📄 Download Reports", layout="wide")
st.title("📄 Download Energy Usage Reports (PDF)")

# 📥 Load energy data
@st.cache_data
def load_energy_data(path):
    df = pd.read_csv(path)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['date'] = df['timestamp'].dt.date
    return df

df = load_energy_data("data/energy_sample.csv")
daily_summary = df.groupby('date')['consumption'].sum().reset_index()

# 📊 Show data table
st.subheader("🔍 Daily Energy Summary")
st.dataframe(daily_summary.rename(columns={"consumption": "Total Consumption (kWh)"}))

# 📥 Download PDF
if st.button("📤 Generate PDF Report"):
    pdf_file = create_pdf(daily_summary)
    with open(pdf_file, "rb") as file:
        st.download_button("📄 Download PDF", file, file_name="energy_report.pdf")
        speak("PDF report is ready for download.")
