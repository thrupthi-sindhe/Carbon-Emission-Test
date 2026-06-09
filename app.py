from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import date
import json

app = Flask(__name__)

# Create Database

def init_db():

    conn = sqlite3.connect('database.db')

    cursor = conn.cursor()

    # DB Action: CREATE TABLE IF NOT EXISTS `emissions`
    # This creates the main table for storing emission records.
    cursor.execute('''

    CREATE TABLE IF NOT EXISTS emissions (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        transport REAL,

        electricity REAL,

        food TEXT,

        total REAL,

        record_date TEXT

    )

    ''')

    conn.commit()

    conn.close()

init_db()

# Database helper

def get_record(record_id):
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    # DB Action: SELECT * FROM emissions WHERE id = ?
    # Retrieves a single emission record by id for details/edit/delete actions.
    cursor.execute("SELECT * FROM emissions WHERE id = ?", (record_id,))
    record = cursor.fetchone()
    conn.close()
    return record

# Home Page

@app.route('/')
def home():
    return render_template('index.html')

# Add Data

@app.route('/add', methods=['GET', 'POST'])

def add():

    if request.method == 'POST':

        name = request.form['name']

        transport = float(request.form['transport'])

        electricity = float(request.form['electricity'])

        food = request.form['food']

        # Carbon Calculation

        transport_emission = transport * 0.21

        electricity_emission = electricity * 0.5

        if food == "Veg":
            food_emission = 2
        else:
            food_emission = 5

        total = (
            transport_emission +
            electricity_emission +
            food_emission
        )

        # Store in Database

        conn = sqlite3.connect('database.db')

        cursor = conn.cursor()

        # DB Action: INSERT INTO emissions
        # Insert a new emission record (name, transport, electricity, food, total, record_date)
        cursor.execute('''

        INSERT INTO emissions
        (
            name,
            transport,
            electricity,
            food,
            total,
            record_date
        )

        VALUES (?, ?, ?, ?, ?, ?)

        ''',

        (
            name,
            transport,
            electricity,
            food,
            total,
            str(date.today())
        ))

        conn.commit()

        conn.close()

        return render_template(
            'add.html',
            message=f"Data Added! Total CO₂ = {total:.2f} kg"
        )

    return render_template('add.html')

# Report Page

@app.route('/report')

def report():

    conn = sqlite3.connect('database.db')

    cursor = conn.cursor()

    # DB Action: SELECT * FROM emissions
    # Retrieve all records for the report page.
    cursor.execute("SELECT * FROM emissions")

    data = cursor.fetchall()

    conn.close()

    message = request.args.get('message')

    return render_template(
        'report.html',
        data=data,
        message=message
    )

# Details Page

@app.route('/details/<int:record_id>')
def details(record_id):
    record = get_record(record_id)
    if not record:
        return report()

    return render_template('details.html', record=record)

# Edit Page

@app.route('/edit/<int:record_id>', methods=['GET', 'POST'])
def edit(record_id):
    record = get_record(record_id)
    if not record:
        return report()

    if request.method == 'POST':
        name = request.form['name']
        transport = float(request.form['transport'])
        electricity = float(request.form['electricity'])
        food = request.form['food']

        transport_emission = transport * 0.21
        electricity_emission = electricity * 0.5
        food_emission = 2 if food == 'Veg' else 5
        total = transport_emission + electricity_emission + food_emission

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        # DB Action: UPDATE emissions
        # Update an existing emission record identified by id
        cursor.execute('''
            UPDATE emissions
            SET name = ?, transport = ?, electricity = ?, food = ?, total = ?, record_date = ?
            WHERE id = ?
        ''',
        (
            name,
            transport,
            electricity,
            food,
            total,
            record['record_date'],
            record_id
        ))
        conn.commit()
        conn.close()

        message = f"Record updated! Total CO₂ = {total:.2f} kg"
        updated_record = get_record(record_id)
        return render_template(
            'add.html',
            message=message,
            record=updated_record,
            is_edit=True
        )

    return render_template('add.html', record=record, is_edit=True)

# Delete Page

@app.route('/delete/<int:record_id>')
def delete(record_id):
    record = get_record(record_id)
    if not record:
        return report()

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    # DB Action: DELETE FROM emissions WHERE id = ?
    # Drop (delete) the record with the given id from the emissions table.
    cursor.execute("DELETE FROM emissions WHERE id = ?", (record_id,))
    conn.commit()
    conn.close()

    return report()

# API for Chart Data

@app.route('/api/chart-data')

def get_chart_data():

    conn = sqlite3.connect('database.db')

    cursor = conn.cursor()

    # Total emissions by category
    # DB Action: SELECT aggregate totals for transport, electricity, and food
    cursor.execute("""SELECT 
                        SUM(transport * 0.21) as transport_total,
                        SUM(electricity * 0.5) as electricity_total,
                        SUM(CASE WHEN food='Veg' THEN 2 ELSE 5 END) as food_total
                    FROM emissions""")

    totals = cursor.fetchone()

    # Emissions by person
    # DB Action: SELECT name, SUM(total) as total_emissions GROUP BY name
    # Retrieve total emissions per person for charting.
    cursor.execute("""SELECT name, SUM(total) as total_emissions 
                       FROM emissions 
                       GROUP BY name 
                       ORDER BY total_emissions DESC""")

    person_data = cursor.fetchall()

    # Food type distribution

    # DB Action: SELECT food, COUNT(*) as count FROM emissions GROUP BY food
    # Retrieve counts per food type for distribution chart.
    cursor.execute("""SELECT food, COUNT(*) as count FROM emissions GROUP BY food""")

    food_data = cursor.fetchall()

    conn.close()

    chart_data = {
        'categories': {
            'transport': totals[0] or 0,
            'electricity': totals[1] or 0,
            'food': totals[2] or 0
        },
        'persons': {
            'names': [p[0] for p in person_data],
            'values': [p[1] for p in person_data]
        },
        'food_distribution': {
            'labels': [f[0] for f in food_data],
            'values': [f[1] for f in food_data]
        }
    }

    return jsonify(chart_data)

if __name__ == '__main__':
    app.run(debug=True)
    