# 🏀 SportIQ - NBA Analytics Dashboard

A python-powered NBA analytics pipeline that seeds a SQLite database,
runs ML models, and generates a fully styled multi-sheet Excel dashboard.

##  📊 Dashboard Sheets
- **Raw Data** - Full player stats with filters
- **Player Stats 2025-26** - Ranked players with conditional formatting
- **Team Summary** - Aggregated team-level stats
- **Season Trends** - Year-over-year performance
- **Salary vs Performance** - Salary efficiency analysis
- **Predictions** - ML-predicted efficiency, breakout score, injury risk
- **Dashboard** - Executive summary view
## 🗂️ Project Structure
- seed_data.py - Seeds player stats into the database
- database.py - DB connection, schema, prediction updates
- queries.py - SQL queries for data extraction
- model.py - ML models (Linear Regression, Random Forest, Breakout Score)
- charts.py - Chart generation
- main.py - Entry point, runs the full pipeline
- SportIQ_Dashboard.xlsx - Generated Excel output

## ⚙️ Run Order
1. python seed_data.py
2. python main.py

## 🔧 Tech Stack
Python | SQLite | pandas | scikit-lear | xlsxwriter | openpyxl

## 👤 Author
Imo Emmanuel Chinedu
Freelance Data Analyst & Developer