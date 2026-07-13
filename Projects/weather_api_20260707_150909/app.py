from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
import os

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'weather.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
ma = Marshmallow(app)

class Weather(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    city = db.Column(db.String(100), unique=True)
    temperature = db.Column(db.Float)
    humidity = db.Column(db.Float)

    def __init__(self, city, temperature, humidity):
        self.city = city
        self.temperature = temperature
        self.humidity = humidity

class WeatherSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Weather

weather_schema = WeatherSchema()
weathers_schema = WeatherSchema(many=True)

@app.route('/weather', methods=['GET'])
def get_weathers():
    all_weathers = Weather.query.all()
    result = weathers_schema.dump(all_weathers)
    return jsonify(result)

@app.route('/weather/<id>', methods=['GET'])
def get_weather(id):
    weather = Weather.query.get(id)
    return weather_schema.jsonify(weather)

@app.route('/weather', methods=['POST'])
def create_weather():
    new_weather = Weather(request.json['city'], request.json['temperature'], request.json['humidity'])
    db.session.add(new_weather)
    db.session.commit()
    return weather_schema.jsonify(new_weather)

@app.route('/weather/<id>', methods=['PUT'])
def update_weather(id):
    weather = Weather.query.get(id)
    weather.city = request.json['city']
    weather.temperature = request.json['temperature']
    weather.humidity = request.json['humidity']
    db.session.commit()
    return weather_schema.jsonify(weather)

@app.route('/weather/<id>', methods=['DELETE'])
def delete_weather(id):
    weather = Weather.query.get(id)
    db.session.delete(weather)
    db.session.commit()
    return jsonify({'message': 'Weather deleted'})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)