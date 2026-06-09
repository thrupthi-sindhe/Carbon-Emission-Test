# Carbon Emission Test — Detailed Student Report

## 1. Project Purpose
This project is a carbon footprint tracking prototype built with Flask and SQLite. It is designed to:
- collect user activity data related to transportation, electricity, and diet
- calculate estimated CO₂ emissions from those activities
- store the data persistently in a local database
- present analytics and trends through a web dashboard

The application is a useful learning example for combining backend web development, database handling, and frontend visualization.

## 2. Why this project matters
Carbon footprint tracking helps people understand how everyday choices impact the environment. By converting transportation, electricity, and diet into CO₂ equivalents, the project teaches:
- emission factor reasoning
- raw data capture and storage
- aggregation and reporting
- user experience design for sustainability tools

## 3. Main Files and Their Roles
- `app.py`
  - main Flask application
  - defines the routes, business logic, database operations, and API output
- `add_sample_data.py`
  - inserts sample test records into `database.db`
  - useful for quickly populating the app with data for demonstrations
- `database.db`
  - SQLite database file containing the `emissions` table and stored records
- `database.sql`
  - currently empty, reserved for future schema export or migrations
- `templates/`
  - contains HTML templates used by Flask
  - `index.html`: home page
  - `add.html`: data entry form
  - `report.html`: analytics dashboard
- `static/`
  - contains app styling and JavaScript assets
  - `style.css`: visual design and layout
  - `script.js`: currently only logs a message, with chart logic embedded in `report.html`

## 4. Data Model and Database Structure
The app uses a single SQLite table called `emissions` with these fields:
- `id` — integer primary key
- `name` — name of the person logging the data
- `transport` — transport distance in km
- `electricity` — electricity usage in units
- `food` — diet type (`Veg` or `Non-Veg`)
- `total` — calculated total CO₂ emissions in kilograms
- `record_date` — date string for the record

This structure is simple and ideal for a demo project.

## 5. Emission Calculation Logic
The app translates user input into CO₂ emissions using fixed emission factors:
- transport: `distance * 0.21` kg CO₂ per km
- electricity: `units * 0.5` kg CO₂ per unit
- food diet:
  - `Veg` → 2 kg CO₂ per day
  - `Non-Veg` → 5 kg CO₂ per day

The total carbon footprint is calculated as:

`total = transport_emission + electricity_emission + food_emission`

This formula is implemented in `app.py` when the form submits.

## 6. User Flow
1. Open the web app at `http://127.0.0.1:5000/`
2. From the home page, click `Add Data`
3. Enter name, transport kilometers, electricity units, and diet type
4. Submit the form to calculate emissions and save the record
5. View analytics on `/report`
   - charts for category breakdown and top contributors
   - a table displaying all stored records

## 7. Flask Routes and Behavior
- `/`
  - renders `templates/index.html`
  - serves as the landing page
- `/add` (GET, POST)
  - GET: renders the form page
  - POST: receives form data, calculates emissions, saves a record, and shows a success message
- `/report`
  - fetches all records from SQLite
  - renders the analytics dashboard template
- `/api/chart-data`
  - returns aggregated chart metrics as JSON
  - used by the analytics page to draw charts dynamically

## 8. Report and Analytics Features
The `/report` page displays:
- a doughnut chart for emissions by category
- a bar chart for total emissions by person
- a pie chart for diet distribution
- summary statistics for total records, total CO₂, average CO₂ per record, and unique users
- a data table showing each individual record

This page demonstrates how to combine backend aggregation with frontend chart visualization.

## 9. Sample Data and Testing
`add_sample_data.py` inserts 10 example records for demonstration. The sample entries include:
- both vegetarian and non-vegetarian users
- a range of transport distances and electricity usage
- records across several dates

Use this file to populate the app quickly when presenting the project.

## 10. How to Run the Project
1. Ensure Python and Flask are installed.
2. From the project root, run:
   ```bash
   python app.py
   ```
3. Visit the app in a browser:
   - `http://127.0.0.1:5000/`
   - `http://localhost:5000/`
4. To add sample data, run:
   ```bash
   python add_sample_data.py
   ```

## 11. Demo Presentation Script
Use these points when explaining the project to a lecturer:
- This app is a carbon tracking prototype for educational use.
- It uses Flask for backend routing and SQLite for storage.
- The data model is intentionally simple for clarity.
- CO₂ emissions are estimated using fixed factors for transport, electricity, and diet.
- The `/add` page shows how form input becomes stored data.
- The `/report` page shows how raw records become analytics and charts.
- `add_sample_data.py` allows you to populate the database with sample records quickly.

## 12. Strengths of the Project
- clean, understandable structure
- easy to extend with more emission factors
- practical use of Flask templates and SQL
- includes analytics visualization
- good basis for a student report or demo

## 13. Recommended Improvements
For a more advanced version, consider:
- moving chart JavaScript into `static/script.js`
- adding form validation and input error handling
- storing `record_date` as a real date type instead of text
- building export or delete record features
- adding user authentication for personal tracking
- defining `database.sql` with the table schema or using migrations

## 14. Conclusion
This carbon emission test folder is a solid academic project that connects environmental awareness with full-stack web development. It is easy to present because the code is simple, the user flow is intuitive, and the analytics are clearly visible.

---

### Presentation Notes
- Mention the value of visual data for environmental impact.
- Show the sample dataset and how it becomes charts.
- Explain the choice of `Veg` vs `Non-Veg` as a simple proxy for dietary emissions.
- Highlight the importance of storing data in a database for repeatable analysis.
- Close with how the project could scale into a more complete sustainability tracker.
