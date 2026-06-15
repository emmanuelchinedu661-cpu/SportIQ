import sqlite3
import pandas as pd
import os

DB_PATH = "data/sportiq.db"

def create_connection():
    connection = sqlite3.connect(DB_PATH)
    return connection

def create_tables(connection):
    cursor = connection.cursor()

    cursor.execute("DROP TABLE IF EXISTS fact_player_stats")
    cursor.execute("DROP TABLE IF EXISTS dim_players")
    cursor.execute("""
         CREATE TABLE IF NOT EXISTS dim_players (
             player_id   INTEGER PRIMARY KEY AUTOINCREMENT,
             player_name TEXT NOT NULL,
             team        TEXT NOT NULL,
             position    TEXT NOT NULL,
             age         INTEGER NOT NULL
         )
    """)

    cursor.execute("""
         CREATE TABLE IF NOT EXISTS fact_player_stats (
             stat_id              INTEGER PRIMARY KEY AUTOINCREMENT,
             player_id            INTEGER NOT NULL,
             season               TEXT NOT NULL,
             points               REAL,
             assists              REAL,
             rebounds             REAL,
             steals               REAL,
             blocks               REAL,
             games_played         INTEGER,
             fg_pct               REAL,
             three_p_pct          REAL,
             ft_pct               REAL,
             salary_m             REAL,
             efficiency_rating    REAL,
             predicted_efficiency REAL DEFAULT 0,
             injury_risk          TEXT DEFAULT 'Unknown',
             breakout_score       REAL DEFAULT 0,
             FOREIGN KEY (player_id) REFERENCES dim_players(player_id)
         )
    """)

    connection.commit()
    print("Table created successfully")

def seed_database(connection):
    df = pd.read_csv("data/nba_stats.csv")
    cursor = connection.cursor()

    # Clear existing data

    cursor.execute("DELETE FROM fact_player_stats")
    cursor.execute("DELETE FROM dim_players")
    cursor.execute("DELETE FROM sqlite_sequence")
    connection.commit()

    # Insert dim_players (unique players only)
    players = df[["Player", "Team", "Position", "Age"]].drop_duplicates(subset=["Player"])
    player_map = {}

    for _, row in players.iterrows():
        cursor.execute("""
            INSERT INTO dim_players (player_name, team, position, age)
            VALUES (?, ?, ?, ?)
        """, (row["Player"], row["Team"], row["Position"], row["Age"]))
        player_map[row["Player"]] = cursor.lastrowid

    # Insert fact_player_stats

    for _, row in df.iterrows():
        player_id = player_map[row["Player"]]
        cursor.execute("""
           INSERT INTO fact_player_stats (
               player_id, season, points, assists, rebounds,
               steals, blocks, games_played, fg_pct, three_p_pct,
               ft_pct, salary_m, efficiency_rating
           ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            player_id,
            row["Season"],
            row["Points"],
            row["Assists"],
            row["Rebounds"],
            row["Steals"],
            row["Blocks"],
            row["Games_Played"],
            row["FG_PCT"],
            row["3P_PCT"],
            row["FT_PCT"],
            row["Salary_M"],
            row["Efficiency_Rating"],
        ))
    connection.commit()
    print(f"Database seeded! {len(df)} rows inserted into fact_player_stats.")
    print(f"{len(players)} players inserted into dim_players.")

def update_predictions(connection):
    df = pd.read_csv("data/nba_stats.csv")

    if "Predicted_Efficiency" not in df.columns:
        print("No predictions found. Run model.py first.")
        return

    cursor = connection.cursor()

    for _, row in df.iterrows():
        cursor.execute("""
            SELECT player_id FROM dim_players
            WHERE player_name = ?
            
        """, (row["Player"],))
        result = cursor.fetchone()
        if result:
            player_id = result[0]
            cursor.execute("""
               UPDATE fact_player_stats
               SET predicted_efficiency = ?,
                   breakout_score = ?,
                   injury_risk = ?
               WHERE player_id = ?
               AND season = ?
            """, (
                row["Predicted_Efficiency"],
                row["Breakout_Score"],
                row["Injury_Risk"],
                player_id,
                row["Season"],
            ))
    connection.commit()
    print("Predictions updated in database!")

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    connection = create_connection()
    create_tables(connection)
    seed_database(connection)
    connection.close()
    print("Database setup complete!")