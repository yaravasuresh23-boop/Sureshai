import unittest
from app import app, db, Weather

class TestWeatherAPI(unittest.TestCase):

    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.drop_all()

    def test_create_weather(self):
        with app.test_client() as client:
            response = client.post('/weather', json={'city': 'New York', 'temperature': 20, 'humidity': 60})
            self.assertEqual(response.status_code, 200)

    def test_get_weathers(self):
        with app.test_client() as client:
            response = client.get('/weather')
            self.assertEqual(response.status_code, 200)

    def test_get_weather(self):
        with app.test_client() as client:
            weather = Weather('New York', 20, 60)
            db.session.add(weather)
            db.session.commit()
            response = client.get('/weather/1')
            self.assertEqual(response.status_code, 200)

    def test_update_weather(self):
        with app.test_client() as client:
            weather = Weather('New York', 20, 60)
            db.session.add(weather)
            db.session.commit()
            response = client.put('/weather/1', json={'city': 'Los Angeles', 'temperature': 25, 'humidity': 70})
            self.assertEqual(response.status_code, 200)

    def test_delete_weather(self):
        with app.test_client() as client:
            weather = Weather('New York', 20, 60)
            db.session.add(weather)
            db.session.commit()
            response = client.delete('/weather/1')
            self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()