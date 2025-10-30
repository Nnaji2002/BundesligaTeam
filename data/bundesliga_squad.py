# Holt den Kader eines Bundesliga-Teams von transfermarkt.de
import requests
from bs4 import BeautifulSoup
import pandas as pd

def get_team_squad(team_name):
    import os
    if team_name == "Bayern München":
        csv_path = os.path.join(os.path.dirname(__file__), '../kader/FC_Bayern_M_nchen___Kader_2025_26__CSV_.csv')
        df = pd.read_csv(csv_path)
        return df[["Spieler", "Position"]]
    if team_name == "Bor. Dortmund" or team_name == "Borussia Dortmund":
        csv_path = os.path.join(os.path.dirname(__file__), '../kader/Borussia_Dortmund___Kader_2025_26__CSV_.csv')
        df = pd.read_csv(csv_path)
        return df[["Spieler", "Position"]]
    # ... weitere Teams können hier ergänzt werden ...
    return pd.DataFrame([])
