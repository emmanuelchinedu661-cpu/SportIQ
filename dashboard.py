import xlsxwriter
from charts import add_bar_chart, add_line_chart, add_column_chart
from queries import (
    get_all_stats,
    get_latest_season_stats,
    get_team_summary,
    get_season_trends,
    get_salary_vs_performance,
    get_predictions
)


def build_dashboard():
    df = get_all_stats()
    df_latest = get_latest_season_stats()
    df_team = get_team_summary()
    df_trends = get_season_trends()
    df_sal = get_salary_vs_performance()
    df_pred = get_predictions()


    workbook = xlsxwriter.Workbook("SportIQ_Dashboard.xlsx")

    # FORMATS
    header_fmt = workbook.add_format({
        "bold": True, "font_color": "#FFFFFF",
        "bg_color": "#1A1A2E", "border": 1,
        "align": "center", "valign": "vcenter",
        "font_size": 11, "font_name": "Calibri"
    })
    cell_fmt = workbook.add_format({
        "border": 1, "align": "center",
        "valign": "vcenter", "font_size": 10,
        "font_name": "Calibri"
    })
    title_fmt = workbook.add_format({
        "bold": True, "font_size": 20,
        "font_color": "#1A1A2E", "font_name": "Calibri"
    })
    subtitle_fmt = workbook.add_format({
        "font_size": 11, "font_color": "#666666",
        "font_name": "Calibri", "italic": True
    })
    kpi_label_fmt = workbook.add_format({
        "bold": True, "font_size": 10,
        "bg_color": "#1A1A2E", "border": 1,
        "align": "center", "font_color": "#FFFFFF",
        "font_name": "Calibri"
    })
    kpi_value_fmt = workbook.add_format({
        "bold": True, "font_size": 16,
        "bg_color": "#16213E", "border": 1,
        "align": "center", "font_color": "#E94560",
        "font_name": "Calibri"
    })
    green_fmt = workbook.add_format({
        "bg_color": "#C6EFCE", "font_color": "#276221",
        "border": 1, "align": "center", "font_name": "Calibri"
    })
    yellow_fmt = workbook.add_format({
        "bg_color": "#FFEB9C", "font_color": "#9C6500",
        "border": 1, "align": "center", "font_name": "Calibri"
    })
    red_fmt = workbook.add_format({
        "bg_color": "#FFC7CE", "font_color": "#9C0006",
        "border": 1, "align": "center", "font_name": "Calibri"
    })
    section_fmt = workbook.add_format({
        "bold": True, "font_size": 13,
        "font_color": "#E94560", "font_name": "Calibri"
    })
    pct_fmt = workbook.add_format({
        "border": 1, "align": "center",
        "num_format": "0.0%", "font_name": "Calibri"
    })
    salary_fmt = workbook.add_format({
        "border": 1, "align": "center",
        "num_format": '$#,##0.00"M"', "font_name": "Calibri"
    })
    high_risk_fmt = workbook.add_format({
        "bg_color": "#FFC7CE", "font_color": "#9C0006",
        "border": 1, "align": "center",
        "bold": True, "font_name": "Calibri"
    })
    low_risk_fmt = workbook.add_format({
        "bg_color": "#C6EFCE", "font_color": "#276221",
        "border": 1, "align": "center",
        "bold": True, "font_name": "Calibri"
    })
    designed_fmt = workbook.add_format({
        "font_size": 10,
        "font_color": "#E94560",
        "italic": True,
        "font_name": "Calibri",
    })

    # SHEET1: RAW DATA
    raw_ws = workbook.add_worksheet("Raw Data")
    raw_ws.set_zoom(90)
    raw_ws.freeze_panes(1, 0)
    raw_ws.set_tab_color("#1A1A2E")

    cols = list(df.columns)
    col_widths = {
        "Player": 24, "Team": 14, "Position": 10, "Age": 6,
        "Season": 10, "Points": 8, "Assists": 8, "Rebounds": 9,
        "Steals": 8, "Blocks": 9, "Games_Played": 14, "FG_PCT": 8,
        "Three_P_PCT": 8, "FT_PCT": 8, "Salary": 12,
        "Efficiency_Rating": 18, "Predicted_Efficiency": 20,
        "Injury_Risk": 12, "Breakout_Score": 15
    }

    for col_idx, col_name in enumerate(cols):
        raw_ws.write(0, col_idx, col_name, header_fmt)
        raw_ws.set_column(col_idx, col_idx, col_widths.get(col_name, 14))

    for row_idx, row in df.iterrows():
        for col_idx, col in enumerate(cols):
            val = row[col]
            if col in ["FG_PCT", "Three_P_PCT", "FT_PCT"]:
                raw_ws.write(row_idx + 1, col_idx, val, pct_fmt)
            elif col == "Salary_M":
                raw_ws.write(row_idx + 1, col_idx, val, salary_fmt)
            else:
                raw_ws.write(row_idx + 1, col_idx, val, cell_fmt)
    # SHEET 2: PLAYER STATS 2025-26---

    player_ws = workbook.add_worksheet("Player Stats 2025-26")
    player_ws.set_zoom(90)
    player_ws.freeze_panes(3, 0)
    player_ws.set_tab_color("#E94560")

    player_ws.write("A1", "SportIQ - Player Performance Rankings (2025-26)", title_fmt) # type: ignore
    player_ws.write("A2", "Green = Above Average | Yellow = Average | Red = Below Average", subtitle_fmt) # type: ignore

    avg_pts = df_latest["Points"].mean()
    avg_eff = df_latest["Efficiency_Rating"].mean()

    player_headers = ["Rank", "Player", "Team", "Position", "Age", "Points",
                      "Assists", "Rebounds", "Steals", "Blocks",
                      "Games", "FG%", "3P%", "FT%", "Salary($M)", "Efficiency", "Injury Risk"]

    player_cols = ["Player", "Team", "Position", "Age", "Points",
                   "Assists", "Rebounds", "Steals", "Blocks",
                   "Games_Played", "FG_PCT", "Three_P_PCT", "FT_PCT",
                   "Salary_M", "Efficiency_Rating", "Injury_Risk"]
    widths = [6, 24, 14, 10, 6, 8, 8, 9, 8, 8, 8, 8, 8, 8, 12, 12, 12]

    for col_idx, (h, w) in enumerate(zip(player_headers, widths)):
        player_ws.write(2, col_idx, h, header_fmt)
        player_ws.set_column(col_idx, col_idx, w)

    for row_idx, row in df_latest.iterrows():
        player_ws.write(row_idx + 3, 0, row_idx + 1, cell_fmt)
        for col_idx, col in enumerate(player_cols):
            val = row[col]
            actual_col = col_idx + 1
            if col == "Points":
                fmt = green_fmt if val >= avg_pts * 1.1 else (yellow_fmt if val >= avg_pts * 0.9 else red_fmt)
            elif col == "Efficiency_Rating":
                fmt = green_fmt if val >= avg_eff * 1.1 else (yellow_fmt if val >= avg_eff * 0.9 else red_fmt)
            elif col == "Injury_Risk":
                fmt = high_risk_fmt if val == "High" else low_risk_fmt
            elif col in ["FG_PCT", "Three_P_PCT", "FT_PCT"]:
                fmt = pct_fmt
            elif col == "Salary_M":
                fmt = salary_fmt
            else:
                fmt = cell_fmt
            player_ws.write(row_idx + 3, actual_col, val, fmt)

    # SHEET 3: TEAM SUMMARY ---

    team_ws = workbook.add_worksheet("Team Summary")
    team_ws.set_zoom(90)
    team_ws.set_tab_color("#0F3460")

    team_ws.write("A1", "SportIQ - Team Performance Summary (2025-26)", title_fmt)# type: ignore

    team_headers = ["Teams", "Avg Points", "Avg Assists", "Avg Rebounds",
                    "Avg Efficiency", "Total Salary($M)", "Best Player", "High Risk Players"]
    team_widths = [14, 12, 12, 14, 14, 16, 24, 18]

    for col_idx, (h, w) in enumerate(zip(team_headers, team_widths)):
        team_ws.write(2, col_idx, h, header_fmt)
        team_ws.set_column(col_idx, col_idx, w)

    for row_idx, row in df_team.iterrows():
        high_risk = int(row["High_Risk_Count"])
        team_ws.write(row_idx + 3, 0, row["Team"], cell_fmt)
        team_ws.write(row_idx + 3, 1, row["Avg_Points"], cell_fmt)
        team_ws.write(row_idx + 3, 2, row["Avg_Assists"], cell_fmt)
        team_ws.write(row_idx + 3, 3, row["Avg_Rebounds"], cell_fmt)
        team_ws.write(row_idx + 3, 4, row["Avg_Efficiency"], cell_fmt)
        team_ws.write(row_idx + 3, 5, row["Total_Salary"], salary_fmt)
        team_ws.write(row_idx + 3, 6, row.get("Best_Player", "N/A"), cell_fmt)
        team_ws.write(row_idx + 3, 7, high_risk, red_fmt if high_risk > 0 else green_fmt)

    # -- SHEET 4: SEASON TRENDS ---
    trend_ws = workbook.add_worksheet("Season Trends")
    trend_ws.set_zoom(90)
    trend_ws.set_tab_color("#533483")

    trend_ws.write("A1", "SportIQ - Season Trends Analysis", title_fmt)#type: ignore

    trend_headers = ["Season", "Avg Points", "Avg Assists", "Avg Rebounds",
                     "Avg Efficiency", "Avg Salary($M)"]
    trend_widths = [10, 12, 12, 14, 14, 16]

    for col_idx, (h, w) in enumerate(zip(trend_headers, trend_widths)):
        trend_ws.write(2, col_idx, h, header_fmt)
        trend_ws.set_column(col_idx, col_idx, w)

    for row_idx, row in df_trends.iterrows():
        trend_ws.write(row_idx + 3, 0, row["Season"], cell_fmt)
        trend_ws.write(row_idx + 3, 1, row["Avg_Points"], cell_fmt)
        trend_ws.write(row_idx + 3, 2, row["Avg_Assists"], cell_fmt)
        trend_ws.write(row_idx + 3, 3, row["Avg_Rebounds"], cell_fmt)
        trend_ws.write(row_idx + 3, 4, row["Avg_Efficiency"], cell_fmt)
        trend_ws.write(row_idx + 3, 5, row["Avg_Salary"], salary_fmt)

    #-- SHEET 5: SALARY VS PERFORMANCE --
    salary_ws = workbook.add_worksheet("Salary vs Performance")
    salary_ws.set_zoom(90)
    salary_ws.set_tab_color("#E94560")

    salary_ws.write("A1", "SportIQ - Salary vs Performance Insight (2025-26)", title_fmt)#type: ignore
    salary_ws.write("A2", "Are high earners delivering value?", subtitle_fmt)#type: ignore

    sal_headers = ["Player", "Team", "Salary($M)", "Points", "Efficiency", "Value Rating"]
    sal_widths = [24, 14, 12, 10, 12, 14]

    for col_idx, (h, w) in enumerate(zip(sal_headers, sal_widths)):
        salary_ws.write(2, col_idx, h, header_fmt)
        salary_ws.set_column(col_idx, col_idx, w)

    avg_value = df_sal["Value_Rating"].mean()

    for row_idx, row in df_sal.iterrows():
        val_rating = row["Value_Rating"]
        vfmt = green_fmt if val_rating >= avg_value * 1.1 else (yellow_fmt if val_rating >= avg_value * 0.9 else red_fmt)
        salary_ws.write(row_idx + 3, 0, row["Player"], cell_fmt)
        salary_ws.write(row_idx + 3, 1, row["Team"], cell_fmt)
        salary_ws.write(row_idx + 3, 2, row["Salary_M"], salary_fmt)
        salary_ws.write(row_idx + 3, 3, row["Points"], cell_fmt)
        salary_ws.write(row_idx + 3, 4, row["Efficiency_Rating"], cell_fmt)
        salary_ws.write(row_idx + 3, 5, val_rating, vfmt)

    # SHEET 6: PREDICTIONS --

    pred_ws = workbook.add_worksheet("Predictions")
    pred_ws.set_zoom(90)
    pred_ws.set_tab_color("#E94560")

    pred_ws.write("A1", "SportIQ - ML Predictions & Insights (2025-26)", title_fmt)#type: ignore
    pred_ws.write("A2", "Powered by Linear Regression, Random Forest & Breakout Score Model", subtitle_fmt)#type: ignore

    pred_headers = ["Player", "Team", "Age", "Actual Efficiency",
                        "Predicted Efficiency", "Difference",
                        "Injury Risk", "Breakout Score"]

    pred_widths = [24, 14, 6, 16, 18, 12, 12, 14]

    for col_idx, (h, w) in enumerate(zip(pred_headers, pred_widths)):
        pred_ws.write(2, col_idx, h, header_fmt)
        pred_ws.set_column(col_idx, col_idx, w)
    for row_idx, row in df_pred.iterrows():
        diff = row["Difference"]
        diff_fmt = green_fmt if diff > 0 else red_fmt
        pred_ws.write(row_idx + 3, 0, row["Player"], cell_fmt)
        pred_ws.write(row_idx + 3, 1, row["Team"], cell_fmt)
        pred_ws.write(row_idx + 3, 2, row["Age"], cell_fmt)
        pred_ws.write(row_idx + 3, 3, row["Efficiency_Rating"], cell_fmt)
        pred_ws.write(row_idx + 3, 4, row["Predicted_Efficiency"], cell_fmt)
        pred_ws.write(row_idx + 3, 5, diff, diff_fmt)
        pred_ws.write(row_idx + 3, 6, row["Injury_Risk"],
                      high_risk_fmt if row["Injury_Risk"] == "High" else low_risk_fmt)
        try:
            breakout_val = float(str(row["Breakout_Score"]).strip())
        except (ValueError, TypeError):
            breakout_val = 0.0
        pred_ws.write(row_idx + 3, 7, row["Breakout_Score"],
                      green_fmt if breakout_val > 0 else cell_fmt)

    # SHEET 7: CHART DATA (hidden) __

    chart_ws = workbook.add_worksheet("ChartData")
    chart_ws.hide()

    top10 = df_latest.head(10).reset_index(drop=True)
    chart_ws.write(0, 0, "Player")
    chart_ws.write(0, 1, "Points")
    chart_ws.write(0, 2, "Efficiency")
    chart_ws.write(0, 3, "Predicted_Efficiency")
    for i, row in top10.iterrows():
        chart_ws.write(i + 1, 0, row["Player"])
        chart_ws.write(i + 1, 1, row["Points"])
        chart_ws.write(i + 1, 2, row["Efficiency_Rating"])
        chart_ws.write(i + 1, 3, row["Predicted_Efficiency"])

    chart_ws.write(0, 5, "Season")
    chart_ws.write(0, 6, "Avg Points")
    chart_ws.write(0, 7, "Avg Assists")
    chart_ws.write(0, 8, "Avg Rebounds")
    chart_ws.write(0, 9, "Avg Efficiency")
    for i, row in df_trends.iterrows():
        chart_ws.write(i + 1, 5, row["Season"])
        chart_ws.write(i + 1, 6, row["Avg_Points"])
        chart_ws.write(i + 1, 7, row["Avg_Assists"])
        chart_ws.write(i + 1, 8, row["Avg_Rebounds"])
        chart_ws.write(i + 1, 9, row["Avg_Efficiency"])
    chart_ws.write(0, 11, "Team")
    chart_ws.write(0, 12, "Avg Points")
    chart_ws.write(0, 13, "Total Salary")
    for i, row in df_team.iterrows():
        chart_ws.write(i + 1, 11, row["Team"])
        chart_ws.write(i + 1, 12, row["Avg_Points"])
        chart_ws.write(i + 1, 13, row["Total_Salary"])
    # --SHEET 8: DASHBOARD ---

    dash_ws = workbook.add_worksheet("Dashboard")
    dash_ws.set_zoom(90)
    dash_ws.set_tab_color("#E94560")
    dash_ws.set_column("A:A", 2)#type: ignore


    dash_ws.write("B1", "SportIQ NBA Analytics Dashboard", title_fmt)#type: ignore
    dash_ws.write("B2", "Season 2025-26 | 16 Players | 3 Season | ML Predictions Included", subtitle_fmt)#type: ignore
    dash_ws.write("B3", "Designed & Built by Imo Emmanuel Chinedu | Data Analyst & Developer", designed_fmt)#type:ignore

    dash_ws.write("B4", "KEY PERFORMANCE INDICATORS", section_fmt)#type: ignore

    top_scorer = df_latest.loc[df_latest["Points"].idxmax(), "Player"]
    top_pts = df_latest["Points"].max()
    avg_pts_kpi = round(df_latest["Points"].mean(), 1)
    top_eff_player = df_latest.loc[df_latest["Efficiency_Rating"].idxmax(), "Player"]
    top_eff = df_latest["Efficiency_Rating"].max()
    best_value = df_sal.iloc[0]["Player"]
    total_salary = round(df_latest["Salary_M"].sum(), 1)
    high_risk_count = len(df_latest[df_latest["Injury_Risk"] == "High"])
    breakout_candidates = df_pred[df_pred["Breakout_Score"].astype(float) > 0].sort_values("Breakout_Score", ascending=False)
    breakout_player = breakout_candidates.iloc[0]["Player"] if len(breakout_candidates) > 0 else "N/A"

    kpis = [
        ("Top Scorer", top_scorer),
        ("Top Points/G", top_pts),
        ("League Avg Pts", avg_pts_kpi),
        ("Top Efficiency", f"{top_eff_player} ({top_eff})"),
        ("Best Value Player", best_value),
        ("Total Salary Pool", f"${total_salary}M"),
        ("High Risk Players", high_risk_count),
        ("Top Breakout Pick", breakout_player),
    ]

    for i, (label, value) in enumerate(kpis):
        col = i * 2 + 1
        dash_ws.write(4, col, label, kpi_label_fmt)
        dash_ws.write(5, col, str(value), kpi_value_fmt)
        dash_ws.set_column(col, col, 24)

    dash_ws.write("B8", "PERFORMANCE CHARTS", section_fmt)#type:ignore

    add_bar_chart(
        workbook, dash_ws,
        "Top 10 Scorers - 2025-26",
        ("ChartData", 1, 0, 10, 0),
        ("ChartData", 1, 1, 10, 1),
        "B9", "#E94560"
    )

    add_column_chart(
        workbook, dash_ws,
        "Top 10 Efficiency Ratings - 2025-26",
        ("ChartData", 1, 0, 10, 0),
        ("ChartData", 1, 2, 10, 2),
        "L9", "#0F3460"
    )

    add_line_chart(
        workbook, dash_ws,
        "Season Trends - Points, Assists, Rebounds, Efficiency",
        [
            {"name": "Points",     "categories": ("ChartData", 1, 5, 3, 5), "values": ("ChartData", 1, 6, 3, 6)},
            {"name": "Assists",    "categories": ("ChartData", 1, 5, 3, 5), "values": ("ChartData", 1, 7, 3, 7)},
            {"name": "Rebounds",    "categories": ("ChartData", 1, 5, 3, 5), "values": ("ChartData", 1, 8, 3, 8)},
            {"name": "Efficiency",   "categories": ("ChartData", 1, 5, 3, 5), "values": ("ChartData", 1, 9, 3, 9)},
        ],
        "B24"
    )

    add_column_chart(
        workbook, dash_ws,
        "Team Avg Points - 2025-26",
        ("ChartData", 1, 11, 13, 11),
        ("ChartData", 1, 12, 13, 12),
        "L24", "#533483"
    )

    add_bar_chart(
        workbook, dash_ws,
        "Actual vs Predicted Efficiency - 2025-26",
        ("ChartData", 1, 0, 10, 0),
        ("ChartData", 1, 3, 10, 3),
        "B39", "#533483"
    )

    workbook.close()
    print("SportIQ_Dashboard.xlsx created successfully!")
    print("Sheets: Raw Data, Player Stats, Team Summary, Season Trends, Salary vs Performance, Predictions, Dashboard")

if __name__ == "__main__":
    build_dashboard()

