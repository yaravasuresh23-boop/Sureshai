from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import requests

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///weather.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class City(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False)


class Weather(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    city_id = db.Column(db.Integer, db.ForeignKey("city.id"))
    city = db.relationship("City", backref=db.backref("weather", lazy=True))
    temperature = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(200), nullable=False)


with app.app_context():
    db.create_all()


@app.route("/weather", methods=["GET"])
def get_weather():
    city_name = request.args.get("city")
    city = City.query.filter_by(name=city_name).first()
    if city is None:
        return jsonify({"error": "City not found"}), 404
    weather = Weather.query.filter_by(city_id=city.id).first()
    if weather is None:
        api_key = "YOUR_API_KEY"
        base_url = "http://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city_name,
            "appid": api_key,
            "units": "metric"
        }
        response = requests.get(base_url, params=params)
        data = response.json()
        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"]
        new_weather = Weather(city_id=city.id, temperature=temperature, description=description)
        db.session.add(new_weather)
        db.session.commit()
        return jsonify({"temperature": temperature, "description": description})
    return jsonify({"temperature": weather.temperature, "description": weather.description})


@app.route("/city", methods=["POST"])
def add_city():
    data = request.get_json()
    new_city = City(name=data["name"], country=data["country"])
    db.session.add(new_city)
    db.session.commit()
    return jsonify({"message": "City added successfully"})


if __name__ == "__main__":
    app.run(debug=True)