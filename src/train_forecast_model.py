import pandas as pd
from sklearn.ensemble import RandomForestRegressor

def train_forecast_model(df):
    df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
    df['day'] = pd.to_datetime(df['timestamp']).dt.dayofweek
    X = df[['hour', 'day']]
    y = df['consumption']
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model

def predict_usage(model, hour, day):
    X_new = pd.DataFrame([[hour, day]], columns=['hour', 'day'])
    return model.predict(X_new)[0]
