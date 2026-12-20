import sqlite3
connection = sqlite3.connect("drones.db")
cursor = connection.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS drones (
        INTEGER PRIMARY KEY,
        name TEXT,
        battery INTEGER,
        mission TEXT
    )
""")

connection.commit()
connection.close()
print("Таблица роботов создана.")

drones = [
    (1, "Скаут", 90, "Исследование Марса"),
    (2, "Спектр", 25, "Сканирование поверхности"),
    (3, "Вектор", 60, "Доставка оборудования"),
]

for drone in drones:
    cursor.execute("""
        INSERT OR IGNORE INTO robots
        (id, name, battery, mission)
        VALUES (?, ?, ?, ?
    """, drone)

