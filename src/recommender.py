def generate_recommendations(df, threshold=1.5):
    high = df[df['consumption'] > threshold]
    if high.empty:
        return ["Everything looks efficient!"]
    else:
        return [f"Reduce usage at {row['timestamp'].hour}:00 — {row['consumption']} kWh"
                for _, row in high.iterrows()]
