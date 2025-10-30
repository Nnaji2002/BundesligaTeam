# Modell für Bewertung/Prognose von Fußballspielern
# Nutzt die Daten aus fetch_players.py

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

from data.fetch_players import fetch_player_data

def train_model():
    df = fetch_player_data()
    # Vorverarbeitung: Nur numerische Werte, fehlende Werte auffüllen
    df = df.dropna(subset=["Minuten", "xG", "Ballgewinne/90"])  # Rating kann Ziel sein
    X = df[["Minuten", "xG", "Ballgewinne/90"]].apply(pd.to_numeric, errors='coerce').fillna(0)
    y = df["Rating"].apply(pd.to_numeric, errors='coerce').fillna(0)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    print(f"Test-MSE: {mse:.3f}")
    return model, X.columns.tolist()

if __name__ == "__main__":
    model, features = train_model()
    print("Modell trainiert. Features:", features)
