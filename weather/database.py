import sqlite3

class WeatherDatabase:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.c = self.conn.cursor()
        self.c.execute("""CREATE TABLE IF NOT EXISTS weather_data (
            city text,
            country text,
            weather text
        )""")

    def insert_data(self, city, country, weather):
        self.c.execute("INSERT INTO weather_data VALUES (?, ?, ?)", (city, country, weather))
        self.conn.commit()

    def close_connection(self):
        self.conn.close()