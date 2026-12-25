#!/usr/bin/env python3
"""Builds players.json from TheSportsDB (needs a premium key for full squads).

Usage:  python3 fetch_players.py YOUR_API_KEY
Output: players.json  (put it next to index.html)
"""
import json, sys, time, urllib.parse, urllib.request

KEY = sys.argv[1] if len(sys.argv) > 1 else "123"
BASE = f"https://www.thesportsdb.com/api/v1/json/{KEY}/"
PER_CLUB = 20
DELAY = 0.8 if KEY != "123" else 2.2  # stay under the per-minute limit

CLUBS = ["Real Madrid", "Barcelona", "Atletico Madrid", "Sevilla", "Real Sociedad",
         "Manchester City", "Arsenal", "Liverpool", "Chelsea", "Manchester United",
         "Tottenham Hotspur", "Newcastle United", "Aston Villa",
         "Bayern Munich", "Borussia Dortmund", "Bayer Leverkusen", "RB Leipzig",
         "Paris Saint-Germain", "Marseille", "Monaco",
         "Inter Milan", "AC Milan", "Juventus", "Napoli", "Roma", "Atalanta",
         "Benfica", "Porto", "Sporting CP", "Ajax", "PSV Eindhoven",
         "Galatasaray", "Al Hilal", "Al Nassr", "Inter Miami"]

POS = {"goalkeeper": "GK", "centre-back": "CB", "centre back": "CB", "defender": "CB",
       "left-back": "LB", "left back": "LB", "left wing-back": "LB",
       "right-back": "RB", "right back": "RB", "right wing-back": "RB",
       "defensive midfield": "CDM", "central midfield": "CM", "midfielder": "CM",
       "attacking midfield": "CAM", "left midfield": "LW", "right midfield": "RW",
       "left winger": "LW", "right winger": "RW", "centre-forward": "ST",
       "second striker": "ST", "striker": "ST", "forward": "ST"}

ISO = {"England": "GB", "Scotland": "GB", "Wales": "GB", "Northern Ireland": "GB",
       "Spain": "ES", "France": "FR", "Germany": "DE", "Italy": "IT", "Portugal": "PT",
       "Brazil": "BR", "Argentina": "AR", "Netherlands": "NL", "Belgium": "BE",
       "Croatia": "HR", "Uruguay": "UY", "Colombia": "CO", "Mexico": "MX", "USA": "US",
       "United States": "US", "Canada": "CA", "Morocco": "MA", "Egypt": "EG",
       "Nigeria": "NG", "Senegal": "SN", "Ghana": "GH", "Ivory Coast": "CI",
       "Cameroon": "CM", "Algeria": "DZ", "Tunisia": "TN", "Mali": "ML",
       "Norway": "NO", "Sweden": "SE", "Denmark": "DK", "Finland": "FI",
       "Poland": "PL", "Czech Republic": "CZ", "Switzerland": "CH", "Austria": "AT",
       "Serbia": "RS", "Slovenia": "SI", "Slovakia": "SK", "Hungary": "HU",
       "Turkey": "TR", "Greece": "GR", "Ukraine": "UA", "Russia": "RU",
       "Japan": "JP", "South Korea": "KR", "Australia": "AU", "Saudi Arabia": "SA",
       "Ecuador": "EC", "Chile": "CL", "Peru": "PE", "Paraguay": "PY", "Venezuela": "VE",
       "Republic of Ireland": "IE", "Ireland": "IE", "Albania": "AL", "Georgia": "GE",
       "Bosnia and Herzegovina": "BA", "Montenegro": "ME", "Kosovo": "XK",
       "DR Congo": "CD", "Guinea": "GN", "Gabon": "GA", "Iran": "IR", "Israel": "IL"}


def get(path):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(BASE + path, timeout=20) as r:
                data = json.load(r)
            time.sleep(DELAY)
            return data
        except Exception as e:
            print("  retry", attempt + 1, e)
            time.sleep(5)
    return {}


players, seen = [], set()
for club in CLUBS:
    res = get("searchteams.php?t=" + urllib.parse.quote(club)).get("teams") or []
    team = next((t for t in res if t.get("strSport") == "Soccer"), None)
    if not team:
        print("!! team not found:", club)
        continue
    squad = get("lookup_all_players.php?id=" + team["idTeam"]).get("player") or []
    kept = 0
    for p in squad:
        pos = POS.get((p.get("strPosition") or "").strip().lower())
        img = p.get("strCutout") or p.get("strThumb") or p.get("strRender")
        name = (p.get("strPlayer") or "").strip()
        if not (pos and img and name) or name in seen:
            continue
        seen.add(name)
        nat = (p.get("strNationality") or "").strip()
        players.append({"n": name, "p": pos, "c": team["strTeam"],
                        "k": ISO.get(nat, ""), "nat": nat, "i": img})
        kept += 1
        if kept >= PER_CLUB:
            break
    print(f"{team['strTeam']}: {kept} players")

if not players:
    print("No players fetched; keeping any existing players.json")
    sys.exit(0)

# Preserve manually maintained game data when refreshing the player list.
# Match by normalized player name so a fetch does not erase ratings or market values.
try:
    with open("players.json", "r", encoding="utf-8") as f:
        existing_players = json.load(f)
    if not isinstance(existing_players, list):
        existing_players = []
except (FileNotFoundError, json.JSONDecodeError, OSError):
    existing_players = []

def player_key(name):
    return " ".join(str(name or "").casefold().split())

existing_by_name = {
    player_key(p.get("n")): p
    for p in existing_players
    if isinstance(p, dict) and player_key(p.get("n"))
}

preserved = 0
for player in players:
    previous = existing_by_name.get(player_key(player.get("n")), {})
    for field in ("r", "v"):
        if field in previous and previous[field] is not None:
            player[field] = previous[field]
            preserved += 1

with open("players.json", "w", encoding="utf-8") as f:
    json.dump(players, f, ensure_ascii=False, indent=0)
print(f"\\nSaved {len(players)} players to players.json")
print(f"Preserved {preserved} existing rating/market-value fields by player name.")
if len(players) < 500:
    print("Fewer than 500: add more clubs to CLUBS or raise PER_CLUB.")
