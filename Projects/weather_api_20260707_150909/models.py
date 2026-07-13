from app import db, ma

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