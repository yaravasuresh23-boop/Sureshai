Weather API is a simple Flask application that provides a RESTful API for managing weather data. The application uses a SQLite database to store the data.

To run the application, follow these steps:

1. Install the required packages using pip: `pip install -r requirements.txt`
2. Create the database tables using the following command: `python`
3. Run the application using the following command: `python app.py`

The application provides two endpoints:

* GET /weather: Returns a list of all weather data.
* POST /weather: Creates a new weather data entry.

The application uses the following dependencies:

* Flask: A micro web framework for Python.
* Flask-SQLAlchemy: A SQL toolkit for Python.
* Flask-Marshmallow: A library for serializing and deserializing Python objects.

Note: This is a basic application and does not include any error handling or authentication mechanisms.