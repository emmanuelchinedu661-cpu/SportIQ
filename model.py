import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.utils import resample
import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv("data/nba_stats.csv")

features = ["Points", "Assists", "Rebounds", "Steals", "Blocks", "Games_Played", "FG_PCT", "3P_PCT", "FT_PCT", "Age"]
# --- Model 1: Predict Next Season Efficiency-----
print("Training Efficiency Prediction model...")

x = df[features]
y = df["Efficiency_Rating"]

scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

x_train, x_test, y_train, y_test = train_test_split(x_scaled, y, test_size=0.2, random_state=42)

lr = LinearRegression()
lr.fit(x_train, y_train)

df["Predicted_Efficiency"] = lr.predict(x_scaled).round(2)
df["Predicted_Efficiency"] = df["Predicted_Efficiency"].clip(lower=0)

print(f"Efficiency model R² score: {lr.score(x_test, y_test):.2f}")

# Model 2: Injury Risk Classification ---
print("Training Injury Risk model...")
df["Injury_Risk_Label"] = np.where(df["Games_Played"] < 65, 1, 0)

x_risk = df[["Age", "Games_Played", "Salary_M"]]
y_risk = df["Injury_Risk_Label"]

# upsample minority class(high risk) to match majority
high_risk = df[df["Injury_Risk_Label"] == 1]
low_risk = df[df["Injury_Risk_Label"] == 0]

high_risk_unsampled = resample(
    high_risk,
    replace=True,
    n_samples=len(low_risk),
    random_state=42
)

df_balanced = pd.concat([low_risk, high_risk_unsampled])
x_balanced = df_balanced[["Age", "Games_Played", "Salary_M",
                          "Points", "Rebounds", "Blocks"]]
y_balanced = df_balanced["Injury_Risk_Label"]

x_risk_scaled = StandardScaler().fit_transform(x_balanced)

x_train_r, x_test_r, y_train_r, y_test_r = train_test_split(
    x_risk_scaled, y_balanced, test_size=0.2, random_state=42)

rf = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced",
)
rf.fit(x_train_r, y_train_r)
# predict on original unbalanced data
x_original_scaled = StandardScaler().fit_transform(
    df[["Age", "Games_Played", "Salary_M",
        "Points", "Rebounds", "Blocks"]]
)
df["Injury_Risk"] = rf.predict(x_original_scaled)
df["Injury_Risk"] = df["Injury_Risk"].map({0: "Low", 1: "High"})

print(f"Injury Risk model accuracy: {rf.score(x_test_r, y_test_r):.2f}")
print(f"High Risk predictions: {(df['Injury_Risk_Label'] == 'High').sum()}")
print(f"Low Risk predictions: {(df['Injury_Risk'] == 'Low').sum()}")
#--Model 3: Breakout Player Score ---

print("Calculating Breakout Score...")

young_df = df[df["Age"] <= 26].copy()
young_df.loc[:, "Breakout_Score"] = round( #type: ignore
    (young_df["Points"] * 0.4) +
    (young_df["Efficiency_Rating"] * 0.3) +
    (young_df["Assists"] * 0.2) +
    (young_df["Steals"] * 0.1), 2
)

df = df.merge(young_df[["Player", "Season", "Breakout_Score"]], on=["Player", "Season"], how="left")
df["Breakout_Score"] = df["Breakout_Score"].fillna(0).round(2)

# --SAVE----
df.drop(columns=["Injury_Risk_Label"], inplace=True)
df.to_csv("data/nba_stats.csv", index=False)
print(f"Done! Predictions saved. {len(df)} rows updated.")
print("\nNew columns added:")
print(" - Predicted_Efficiency")
print(" - Injury_Risk (Low/High)")
print(" - Breakout_Score (young players only)")



