import sqlite3
import pandas as pd

DB_PATH = "data/sportiq.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def get_all_stats():
    connection = get_connection()
    query = """
        SELECT
            p.player_name     AS Player,
            p.team            AS Team,
            p.position        AS Position,
            p.age             AS Age,
            f.season          AS Season,
            f.points          AS Points,
            f.assists         AS Assists,
            f.rebounds        AS Rebounds,
            f.steals          AS Steals,
            f.blocks          AS Blocks,
            f.games_played    AS Games_Played,
            f.fg_pct          AS FG_PCT,
            f.three_p_pct     AS Three_P_PCT,
            f.ft_pct          AS FT_PCT,
            f.salary_m        AS Salary_M,
            f.efficiency_rating     AS Efficiency_Rating,
            f.predicted_efficiency  AS Predicted_Efficiency,
            f.injury_risk           AS Injury_Risk,
            f.breakout_score        AS Breakout_Score
        FROM fact_player_stats f
        JOIN dim_players p ON f.player_id = p.player_id
        ORDER BY f.season, f.points DESC
    """
    df = pd.read_sql_query(query, connection)
    connection.close()
    return df

def get_latest_season_stats():
    connection = get_connection()
    query = """
        SELECT
            p.player_name     AS Player,
            p.team            AS Team,
            p.position        AS Position,
            p.age             AS Age,
            f.season          AS Season,
            f.points          AS Points,
            f.assists         AS Assists,
            f.rebounds        AS Rebounds,
            f.steals          AS Steals,
            f.blocks          AS Blocks,
            f.games_played    AS Games_Played,
            f.fg_pct          AS FG_PCT,
            f.three_p_pct     AS Three_P_PCT,
            f.ft_pct          AS FT_PCT,
            f.salary_m        AS Salary_M,
            f.efficiency_rating     AS Efficiency_Rating,
            f.predicted_efficiency  AS Predicted_Efficiency,
            f.injury_risk           AS Injury_Risk,
            f.breakout_score        AS Breakout_Score
        FROM fact_player_stats f
        JOIN dim_players p ON f.player_id = p.player_id
        WHERE f.season = '2025-26'
        ORDER BY f.points DESC
    """
    df = pd.read_sql_query(query, connection)
    connection.close()
    return df

def get_team_summary():
    connection = get_connection()
    query = """
        SELECT
            p.team                     AS Team,
            ROUND(AVG(f.points), 1)    AS Avg_Points,
            ROUND(AVG(f.assists), 1)   AS Avg_Assists,
            ROUND(AVG(f.rebounds), 1)  AS Avg_Rebounds,
            ROUND(AVG(f.efficiency_rating), 1)  AS Avg_Efficiency,
            ROUND(SUM(f.salary_m), 2)        AS Total_Salary,
            (SELECT p2.player_name
            FROM dim_players p2
            JOIN fact_player_stats f2 ON p2.player_id = f2.player_id
            WHERE p2.team = p.team
            AND f2.season = '2025-26'
            ORDER BY f2.points DESC
            LIMIT 1)                       AS Best_Player,
            COUNT(CASE WHEN f.injury_risk = 'High' THEN 1 END) AS High_Risk_Count
        FROM fact_player_stats f
        JOIN dim_players p ON f.player_id = p.player_id
        WHERE f.season = '2025-26'
        GROUP BY p.team
        ORDER BY Avg_Points DESC
    """
    df = pd.read_sql_query(query, connection)
    connection.close()
    return df

def get_season_trends():
    connection = get_connection()
    query = """
        SELECT
            f.season                           AS Season,
            ROUND(AVG(f.points), 1)             AS Avg_Points,
            ROUND(AVG(f.assists), 1)            AS Avg_Assists,
            ROUND(AVG(f.rebounds), 1)           AS Avg_Rebounds,
            ROUND(AVG(f.efficiency_rating), 1)  AS Avg_Efficiency,
            ROUND(AVG(f.salary_m), 2)           AS Avg_Salary
        FROM fact_player_stats f
        GROUP BY f.season
        ORDER BY f.season
    """
    df = pd.read_sql_query(query, connection)
    connection.close()
    return df

def get_salary_vs_performance():
    connection = get_connection()
    query = """
        SELECT
            p.player_name    AS Player,
            p.team           AS Team,
            f.salary_m       AS Salary_M,
            f.points         AS Points,
            f.efficiency_rating   AS Efficiency_Rating,
            ROUND(f.efficiency_rating / f.salary_m, 3)  AS Value_Rating
        FROM fact_player_stats f
        JOIN dim_players p ON f.player_id = p.player_id
        WHERE f.season = '2025-26'
        ORDER BY Value_Rating DESC
    """
    df = pd.read_sql_query(query, connection)
    connection.close()
    return df
def get_predictions():
    connection = get_connection()
    query = """
        SELECT
            p.player_name           AS Player,
            p.team                  AS Team,
            p.age                   AS Age,
            f.efficiency_rating     AS Efficiency_Rating,
            f.predicted_efficiency  AS Predicted_Efficiency,
            ROUND(f.predicted_efficiency - f.efficiency_rating, 2) AS Difference,
            f.injury_risk                       AS Injury_Risk,
            CAST(f.breakout_score AS REAL)       AS Breakout_Score
        FROM fact_player_stats f
        JOIN dim_players p ON f.player_id = p.player_id
        WHERE f.season = '2025-26'
        ORDER BY f.efficiency_rating DESC
    """
    df = pd.read_sql_query(query, connection)
    connection.close()
    return df

if __name__ == "__main__":
    print("Testing queries...")
    print("\nLatest Season Stats:")
    print(get_latest_season_stats().head().to_string())
    print("\nTeam Summary:")
    print(get_team_summary().to_string())
    print("\nSeason Trends:")
    print(get_season_trends().to_string())
    print("\nAll queries working!")
