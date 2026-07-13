from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import sessionmaker
from flask_marshmallow import Marshmallow

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///weather.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
ma = Marshmallow(app)

class Weather(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    city = db.Column(db.String(100), nullable=False)
    temperature = db.Column(db.String(100), nullable=False)
    humidity = db.Column(db.String(100), nullable=False)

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
def get_weather():
    all_weather = Weather.query.all()
    result = weathers_schema.dump(all_weather)
    return jsonify(result)

@app.route('/weather', methods=['POST'])
def create_weather():
    new_weather = Weather(request.json['city'], request.json['temperature'], request.json['humidity'])
    db.session.add(new_weather)
    db.session.commit()
    return jsonify(weather_schema.dump(new_weather))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)