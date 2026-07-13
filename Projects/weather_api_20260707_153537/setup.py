from setuptools import setup

setup(
    name='weather-api',
    version='1.0',
    packages=['app'],
    install_requires=['Flask', 'Flask-SQLAlchemy', 'Flask-Marshmallow']
)