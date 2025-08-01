import pandas as pd

def detect_inefficiency(df, threshold=1.5):
    """
    Detect time periods where energy usage exceeds a specified threshold.
    Args:
        df (DataFrame): Input DataFrame with 'timestamp' and 'consumption' columns.
        threshold (float): kWh threshold to flag inefficiencies.
    Returns:
        DataFrame: Filtered rows with inefficient energy consumption.
    """
    if 'timestamp' not in df.columns or 'consumption' not in df.columns:
        raise ValueError("DataFrame must contain 'timestamp' and 'consumption' columns.")
    
    df = df.copy()
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    df.dropna(subset=['timestamp'], inplace=True)
    
    # Detect inefficient usages
    inefficient_df = df[df['consumption'] > threshold]
    return inefficient_df.reset_index(drop=True)
