from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
import requests

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///weather.db"
db = SQLAlchemy(app)


class City(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f"City('{self.name}', '{self.temperature}', '{self.humidity}')"


@app.before_first_request
def create_tables():
    db.create_all()


@app.route("/weather", methods=["GET"])
def get_weather():
    city_name = request.args.get("city")
    api_key = "YOUR_API_KEY"
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"
    response = requests.get(base_url)
    weather_data = response.json()
    city = City.query.filter_by(name=city_name).first()
    if city is None:
        city = City(name=city_name, temperature=weather_data["main"]["temp"], humidity=weather_data["main"]["humidity"])
        db.session.add(city)
        db.session.commit()
    return jsonify({"temperature": city.temperature, "humidity": city.humidity})


@app.route("/cities", methods=["GET"])
def get_cities():
    cities = City.query.all()
    output = []
    for city in cities:
        city_data = {"name": city.name, "temperature": city.temperature, "humidity": city.humidity}
        output.append(city_data)
    return jsonify({"cities": output})


if __name__ == "__main__":
    app.run(debug=True)