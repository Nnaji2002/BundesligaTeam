# Dummy-Daten für Bundesliga-Mannschaften und Spielplan
# In der Praxis: API oder echtes Scraping nutzen

BUNDESLIGA_TEAMS = [
    "Bayern München", "Borussia Dortmund", "RB Leipzig", "Bayer Leverkusen", "VfB Stuttgart",
    "Eintracht Frankfurt", "SC Freiburg", "TSG Hoffenheim", "Werder Bremen", "1. FC Heidenheim",
    "FC Augsburg", "VfL Wolfsburg", "Borussia M'gladbach", "1. FC Union Berlin", "Hamburger SV",
    "1. FSV Mainz 05", "1. FC Köln", "FC St. Pauli"
]

# Beispiel-Spielplan: Nächste 2 Gegner pro Team (Dummy)
NEXT_MATCHES = {
    "Bayern München": ["Borussia Dortmund", "RB Leipzig"],
    "Borussia Dortmund": ["Bayern München", "Bayer Leverkusen"],
    "RB Leipzig": ["Bayer Leverkusen", "Bayern München"],
    # ... für alle Teams auffüllen ...
}

def get_teams():
    return BUNDESLIGA_TEAMS

def get_next_matches(team):
    # Für Bayern, Dortmund, Frankfurt: echte Gegner aus CSV
    try:
        from data.fetch_next_opponents import fetch_next_opponents
        result = fetch_next_opponents(team, n=4)
        return [r['name'] for r in result]
    except Exception:
        pass
    return NEXT_MATCHES.get(team, [])
