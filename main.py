
# ...existing code...

from flask import Flask, render_template, request
import pandas as pd
from ml_model import train_model
from data.fetch_players import fetch_player_data
from data.bundesliga_teams import get_teams, get_next_matches
from data.bundesliga_squad import get_team_squad

app = Flask(__name__)

# Hole und verarbeite alle Spieler (nur Bundesliga)
def get_all_players():
    df = fetch_player_data()
    model, features = train_model()
    X = df[[f for f in features if f in df.columns]].apply(pd.to_numeric, errors='coerce').fillna(0)
    df['Rating'] = model.predict(X)
    return df

@app.route('/')
def mannschaften():
    teams = get_teams()
    return render_template('mannschaften.html', teams=teams)

@app.route('/team/<team_name>')
def team_detail(team_name):
    teams = get_teams()
    # next_matches: Liste von Namen oder Dicts mit Name/Logo
    try:
        from data.fetch_next_opponents import fetch_next_opponents
        # Für Bayern, Dortmund, Frankfurt echte Gegner & Logos aus CSV
        next_matches = fetch_next_opponents(team_name, n=4)
        if not next_matches:
            next_matches = [{'name': n, 'logo': None} for n in get_next_matches(team_name)]
    except Exception:
        next_matches = [{'name': n, 'logo': None} for n in get_next_matches(team_name)]
    return render_template('team_detail.html', team=team_name, teams=teams, next_matches=next_matches)

@app.route('/spiel/<team>/<gegner>')
def spiel_detail(team, gegner):
    kader_df = get_team_squad(team)
    df = get_all_players()
    kader = []
    seen = set()
    def map_position(pos):
        pos = pos.lower()
        if 'goalkeeper' in pos:
            return 'Torwart'
        if any(x in pos for x in ['centre-back', 'left-back', 'right-back']):
            return 'Verteidiger'
        if any(x in pos for x in ['defensive midfield', 'central midfield', 'attacking midfield']):
            return 'Mittelfeld'
        if any(x in pos for x in ['left winger', 'right winger', 'centre-forward']):
            return 'Sturm'
        return 'Unbekannt'

    for _, row in kader_df.iterrows():
        name = str(row['Spieler']).strip()
        pos = str(row['Position']).strip()
        # Entferne Positionsbezeichnung aus dem Namen, falls vorhanden
        for position_word in [pos, 'Torwart', 'Innenverteidiger', 'Linker Verteidiger', 'Rechter Verteidiger', 'Mittelfeld', 'Stürmer', 'Angreifer', 'Abwehr', 'Mittelfeldspieler', 'Angriff', 'Verteidiger', 'Außenverteidiger', 'Defensives', 'Offensives', 'Zentral', 'Linksaußen', 'Rechtsaußen', 'Mittelstürmer']:
            if position_word and position_word in name:
                name = name.replace(position_word, '').strip()
        if not name or name in seen:
            continue
        seen.add(name)
        prognose = df[df['Spieler'].str.contains(name, case=False, na=False)].to_dict(orient='records')
        if prognose:
            p = prognose[0]
        else:
            p = {'Spieler': name, 'Minuten': '', 'xG': '', 'Ballgewinne/90': '', 'Rating': ''}
        p['Position'] = map_position(pos)
        kader.append(p)
    return render_template('spiel_detail.html', team=team, gegner=gegner, kader=kader)

if __name__ == '__main__':
    app.run(debug=True)
