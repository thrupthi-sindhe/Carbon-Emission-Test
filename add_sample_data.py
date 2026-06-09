import sqlite3
from datetime import date, timedelta

# Connect to database
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Sample data with diverse entries
sample_data = [
    ("Alex Johnson", 45, 18, "Veg", "2026-05-11"),
    ("Emma Wilson", 60, 22, "Non-Veg", "2026-05-11"),
    ("David Lee", 35, 12, "Veg", "2026-05-10"),
    ("Lisa Brown", 80, 25, "Non-Veg", "2026-05-10"),
    ("Chris Davis", 55, 16, "Veg", "2026-05-10"),
    ("Rachel Green", 70, 20, "Non-Veg", "2026-05-09"),
    ("Tom Anderson", 25, 8, "Veg", "2026-05-09"),
    ("Sophie Turner", 65, 19, "Non-Veg", "2026-05-09"),
    ("James Martin", 40, 14, "Veg", "2026-05-08"),
    ("Olivia Taylor", 75, 23, "Non-Veg", "2026-05-08"),
]

# Insert data
for name, transport, electricity, food, record_date in sample_data:
    # Calculate emissions
    transport_emission = transport * 0.21
    electricity_emission = electricity * 0.5
    food_emission = 2 if food == "Veg" else 5
    total = transport_emission + electricity_emission + food_emission
    
    cursor.execute('''
        INSERT INTO emissions
        (name, transport, electricity, food, total, record_date)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (name, transport, electricity, food, total, record_date))

conn.commit()
conn.close()

print("✅ Successfully added 10 sample records to the database!")
