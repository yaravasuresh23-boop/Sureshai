from setuptools import setup

setup(
    name='weather-app',
    version='1.0',
    packages=['app'],
    install_requires=['flask', 'flask_sqlalchemy']
)