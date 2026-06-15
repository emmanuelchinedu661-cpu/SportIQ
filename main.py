import os
from seed_data import df
from database import create_connection, create_tables, seed_database, update_predictions
from dashboard import build_dashboard

def main():
    # - Step 1: Create data folder --
    os.makedirs("data", exist_ok=True)
    print("=" * 50)
    print(" SportIQ NBA Analytics Pipeline")
    print("=" * 50)

    # - Step 2: Save CSV ---
    print("\nStep 1: Saving NBA stats to CSV...")
    df.to_csv("data/nba_stats.csv", index=False)
    print(f"Done! {len(df)} rows saved to data/nba_stats.csv")

    #-- Step 3: Setup SQLite Database ---
    print("\nStep 2: Setting up SQLite database...")
    connection = create_connection()
    create_tables(connection)
    seed_database(connection)
    connection.close()
    print("Database set!")

    # Step 4: Run ML Predictions ---
    print("\nStep 3: Running ML predictions...")
    exec(open("model.py").read())
    print("Done!")

    # -- Step 5: Update Predictions in Database ---
    print("\nStep 4: Updating predictions in database...")
    connection = create_connection()
    update_predictions(connection)
    connection.close()
    print("Database updated!")

    # -- Step 6: Build Excel Dashboard ---
    print("\nStep 5: Creating Excel dashboard...")
    build_dashboard()

    # --- DONE---
    print("\n" + "=" * 50)
    print("  Pipeline Complete!")
    print("=" * 50)
    print("\nOutput: SportIQ_Dashboard.xlsx")
    print("\nSheets included:")
    print(" 1. Raw Data")
    print(" 2. Player Stats 2025-26")
    print(" 3. Team Summary")
    print(" 4. Season Trends")
    print(" 5. Salary vs Performance")
    print(" 6. Predictions")
    print(" 7. ChartData (hidden)")
    print(" 8. Dashboard")

if __name__ == "__main__":
    main()