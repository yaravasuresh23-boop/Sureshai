from marshmallow import Schema, fields

class WeatherSchema(Schema):
    id = fields.Int()
    city = fields.Str()
    temperature = fields.Str()
    humidity = fields.Str()