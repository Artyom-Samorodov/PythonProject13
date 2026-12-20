import sqlite3
connection = sqlite3.connect("drones.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT id, name, battery, mission
    FROM drones
""")

drones = cursor.fetchall()

for drones_id, name, battery, mission in drones:
    print(
        f"№{drones_id}. {name} "
        f"заряд: {battery}%, миссия: {mission}"
    )
connection.close()

cursor.execute("""
    SELECT name, battery, mission
    FROM drones
    WHERE battery >= ?
    ORDER BY battery
""", (50,))

print("дроны с зарядом больше или равным 50%")

for name, battery, mission in drones:
    print(
        f"{name} — заряд: {battery}%, "
        f"статус: {mission}"
    )

