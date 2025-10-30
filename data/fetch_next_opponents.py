import pandas as pd
import os

def get_logo_filename(team_name):
    mapping = {
        "Bayern Munich": "BayernMuenchen.png",
        "Bor. Dortmund": "BorussiaDortmund.png",
        "Borussia Dortmund": "BorussiaDortmund.png",
        "1.FC Köln": "1.FCKoeln.png",
        "FC Augsburg": "FCAugsburg.png",
        "Hamburger SV": "Hamburg.png",
        "VfB Stuttgart": "VfBStuttgart.png",
        "Bayer 04 Leverkusen": "BayerLeverkusen.png",
        "B. Leverkusen": "BayerLeverkusen.png",
        "TSG Hoffenheim": "TSGHoffenheim.png",
        "SC Freiburg": "SCFreiburg.png",
        "FC St. Pauli": "Pauli.png",
        "1.FC Heidenheim": "1.FCHeidenheim.png",
        "1.FSV Mainz 05": "1.FSVMainz05.png",
    }
    return mapping.get(team_name, team_name.replace(' ', '').replace("'", '').replace('.', '').replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss') + '.png')


def fetch_next_opponents(team, n=4):
    # Automatische CSV-Suche für alle Teams
    # Erzeuge Dateinamen aus Teamname
    base = team.replace(' ', '_').replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss').replace("'", '').replace('.', '')
    file_name = f"{base}___N_chste_Bundesliga-Gegner__CSV_.csv"
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'Downloads', file_name)
    if not os.path.exists(csv_path):
        return []
    try:
        df = pd.read_csv(csv_path)
        gegner = df['Gegner'].head(n).tolist()
        result = []
        for name in gegner:
            result.append({
                'name': name,
                'logo': get_logo_filename(name)
            })
        return result
    except Exception:
        return []

if __name__ == "__main__":
    print("Bayern München:", fetch_next_opponents("Bayern München"))
    print("Borussia Dortmund:", fetch_next_opponents("Borussia Dortmund"))
    print("Eintracht Frankfurt:", fetch_next_opponents("Eintracht Frankfurt"))
