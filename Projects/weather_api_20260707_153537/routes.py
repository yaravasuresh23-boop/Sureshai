from flask import Blueprint, jsonify, request
from app import db
from app.models import Weather
from app.schemas import WeatherSchema

weather = Blueprint('weather', __name__)

@weather.route('/weather', methods=['GET'])
def get_weather():
    all_weather = Weather.query.all()
    schema = WeatherSchema(many=True)
    result = schema.dump(all_weather)
    return jsonify(result)

@weather.route('/weather', methods=['POST'])
def create_weather():
    new_weather = Weather(request.json['city'], request.json['temperature'], request.json['humidity'])
    db.session.add(new_weather)
    db.session.commit()
    schema = WeatherSchema()
    return jsonify(schema.dump(new_weather))