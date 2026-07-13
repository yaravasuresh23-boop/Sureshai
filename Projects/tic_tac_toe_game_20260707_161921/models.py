from app import db

class Game(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    board = db.Column(db.String(9), default='         ')
    turn = db.Column(db.String(1), default='X')

    def __repr__(self):
        return f'Game {self.id}'