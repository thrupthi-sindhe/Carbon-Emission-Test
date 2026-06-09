# Carbon Emission Test Project Report

## Overview
This project is a simple Flask-based carbon footprint tracking application. It collects user data for:
- transport distance (km)
- electricity consumption (units)
- diet type (Veg / Non-Veg)

It calculates estimated CO₂ emissions, stores records in a local SQLite database, and provides an analytics dashboard.

## Core Functionality
- `app.py`: main Flask application
  - `/` renders the home dashboard
  - `/add` shows and processes the emission data entry form
  - `/report` renders the analytics dashboard with charts and records
  - `/api/chart-data` returns aggregated chart metrics as JSON
- `add_sample_data.py`: inserts sample records into `database.db`
- `database.db`: SQLite database containing recorded emissions
- `database.sql`: currently empty placeholder

## Data Model
The app creates a table named `emissions` with the following columns:
- `id` INTEGER PRIMARY KEY AUTOINCREMENT
- `name` TEXT
- `transport` REAL
- `electricity` REAL
- `food` TEXT
- `total` REAL
- `record_date` TEXT

## Emission Calculation
The app computes CO₂ emissions using these factors:
- transport: `distance * 0.21` kg CO₂
- electricity: `units * 0.5` kg CO₂
- diet: `2` kg CO₂ for Veg, `5` kg CO₂ for Non-Veg

## Templates and UI
- `templates/index.html`: landing page with project description and navigation
- `templates/add.html`: form page for logging new emission records
- `templates/report.html`: analytics dashboard with charts and a detailed record table

## Static Assets
- `static/style.css`: application styling and layout
- `static/script.js`: lightweight JavaScript currently logs a load message; chart rendering logic is embedded in `report.html`

## Usage
1. Ensure Flask is installed.
2. Run the app from the project root:
   ```bash
   python app.py
   ```
3. Open the app in Chrome or another browser:
   - `http://127.0.0.1:5000/`
   - `http://localhost:5000/`

## Notes
- `app.py` includes an `if __name__ == '__main__': app.run(debug=True)` block.
- The analytics page fetches chart data from `/api/chart-data` and renders it using Chart.js.
- `database.sql` is empty, so the database schema is created directly from `app.py`.

## Recommended Improvements
- Move chart initialization into `static/script.js` for cleaner separation of concerns.
- Add database migration support or use `database.sql` for schema definition.
- Add validation and error handling for input values.
- Add a reset or export option for tracked emission records.

## Summary
This folder contains a working carbon emission tracking prototype with data entry, persistent storage, and analytics visualization. The most important file is `app.py`, and the report dashboard is accessible at `/report` once the app is running.
