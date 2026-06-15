import os
import pandas as pd
import random

os.makedirs("data", exist_ok=True)
random.seed(42)

players = [
    ("Lebron James", "Lakers", "SF", 40),
    ("Stephen Curry", "Warriors", "PG", 37),
    ("Kevin Durant", "Rockets", "SF", 37),
    ("Giannis Antetokounmpo", "Bucks", "PF", 30),
    ("Luka Doncic", "Lakers", "PG", 26),
    ("Jayson Tatum", "Celtics", "SF", 27),
    ("Joel Embiid", "76ers", "C", 31),
    ("Nikola Jokic", "Nuggets", "C", 30),
    ("Devin Booker", "Suns", "SG", 29),
    ("Shai Gilgeous-Alexander", "Thunder", "PG", 26),
    ("Anthony Edwards", "Timberwolves", "SG", 23),
    ("Zion Williamson", "Pelicans", "PF", 24),
    ("Dylan Harper", "Spurs", "SG", 20),
    ("Jalen Brunson", "Knicks", "PG", 29),
    ("Kawhi Leonard", "Clippers", "SF", 34),
]

seasons = ["2021-22", "2022-23", "2023-24", "2024-25", "2025-26"]
rows = []
for season in seasons:
    for player, team, position, age in players:
        points = round(random.uniform(15.0, 35.0), 1)
        assists = round(random.uniform(2.0, 11.0), 1)
        rebounds = round(random.uniform(3.0, 13.0), 1)
        steals = round(random.uniform(0.5, 2.5), 1)
        blocks = round(random.uniform(0.3, 2.0), 1)
        games = random.randint(35, 82)
        fg_pct = round(random.uniform(0.42, 0.62), 3)
        three_pct = round(random.uniform(0.30, 0.45), 3)
        ft_pct = round(random.uniform(0.70, 0.95), 3)
        salary = round(random.uniform(10.0, 45.0), 2)
        efficiency = round((points + rebounds + assists + steals + blocks) / games * 10, 1)

        rows.append({
            "Player":  player,
            "Team":  team,
            "Position": position,
            "Age": age,
            "Season": season,
            "Points": points,
            "Assists": assists,
            "Rebounds": rebounds,
            "Steals": steals,
            "Blocks": blocks,
            "Games_Played": games,
            "FG_PCT": fg_pct,
            "3P_PCT": three_pct,
            "FT_PCT": ft_pct,
            "Salary_M": salary,
            "Efficiency_Rating": efficiency,
        })
df = pd.DataFrame(rows)
df.to_csv("data/nba_stats.csv", index=False)
print(f"Done! {len(df)} rows saved to data/nba_stats.csv")