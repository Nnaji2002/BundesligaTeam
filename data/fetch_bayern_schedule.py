import pandas as pd
import os

CSV_PATH = os.path.join(os.path.dirname(__file__), '..', 'Downloads', 'Bayern___N_chste_Bundesliga-Gegner__CSV_.csv')

def get_logo_filename(team_name):
    # Mapping für spezielle Fälle
    mapping = {
        "Bor. Dortmund": "BorussiaDortmund.png",
        "Bor. M'gladbach": "BorussiaMgladbach.png",
        "B. Leverkusen": "BayerLeverkusen.png",
        "Union Berlin": "1.FCUnionBerlin.png",
        "SC Freiburg": "SCFreiburg.png",
        "FC St. Pauli": "Pauli.png",
        "VfB Stuttgart": "VfBStuttgart.png",
        "1.FSV Mainz 05": "1.FSVMainz05.png",
        "1.FC Heidenheim": "1.FCHeidenheim.png",
        "VfL Wolfsburg": "VfLWolfsburg.png",
        "1.FC Köln": "1.FCKoeln.png",
        "RB Leipzig": "RBLeipzig.png",
        "FC Augsburg": "FCAugsburg.png",
        "Hamburger SV": "Hamburg.png",
        "TSG Hoffenheim": "TSGHoffenheim.png",
        "Werder Bremen": "WerderBremen.png",
        "E. Frankfurt": "EintrachtFrankfurt.png"
    }
    return mapping.get(team_name, team_name.replace(' ', '').replace("'", '').replace('.', '').replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss') + '.png')

def fetch_bayern_next_opponents(n=4):
    df = pd.read_csv(CSV_PATH)
    gegner = df['Gegner'].head(n).tolist()
    result = []
    for name in gegner:
        result.append({
            'name': name,
            'logo': get_logo_filename(name)
        })
    return result

if __name__ == "__main__":
    print(fetch_bayern_next_opponents())
