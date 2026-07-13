from marshmallow import Schema, fields
from flask_marshmallow import Marshmallow

class WeatherSchema(Schema):
    id = fields.Int()
    city = fields.Str()
    temperature = fields.Float()
    humidity = fields.Float()