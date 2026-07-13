from app import db

def create_tables():
    with db.app.app_context():
        db.create_all()

def drop_tables():
    with db.app.app_context():
        db.drop_all()