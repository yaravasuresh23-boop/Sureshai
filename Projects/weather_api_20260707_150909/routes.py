from flask import Blueprint, request, jsonify
from app import app
from models import Weather
from schemas import WeatherSchema

weather_blueprint = Blueprint('weather', __name__)

@weather_blueprint.route('/weather', methods=['GET'])
def get_weathers():
    all_weathers = Weather.query.all()
    result = WeatherSchema(many=True).dump(all_weathers)
    return jsonify(result)

@weather_blueprint.route('/weather/<id>', methods=['GET'])
def get_weather(id):
    weather = Weather.query.get(id)
    return WeatherSchema().jsonify(weather)

@weather_blueprint.route('/weather', methods=['POST'])
def create_weather():
    new_weather = Weather(request.json['city'], request.json['temperature'], request.json['humidity'])
    db.session.add(new_weather)
    db.session.commit()
    return WeatherSchema().jsonify(new_weather)

@weather_blueprint.route('/weather/<id>', methods=['PUT'])
def update_weather(id):
    weather = Weather.query.get(id)
    weather.city = request.json['city']
    weather.temperature = request.json['temperature']
    weather.humidity = request.json['humidity']
    db.session.commit()
    return WeatherSchema().jsonify(weather)

@weather_blueprint.route('/weather/<id>', methods=['DELETE'])
def delete_weather(id):
    weather = Weather.query.get(id)
    db.session.delete(weather)
    db.session.commit()
    return jsonify({'message': 'Weather deleted'})

app.register_blueprint(weather_blueprint)