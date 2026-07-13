import os

class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///qr_code_generator.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False