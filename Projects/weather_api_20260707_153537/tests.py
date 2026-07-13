import unittest
from app import create_app, db

class TestWeatherAPI(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_weather.db'
        self.appctx = self.app.app_context()
        self.appctx.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.appctx.pop()

    def test_get_weather(self):
        response = self.app.test_client().get('/weather')
        self.assertEqual(response.status_code, 200)

    def test_create_weather(self):
        response = self.app.test_client().post('/weather', json={'city': 'New York', 'temperature': '25', 'humidity': '60'})
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()