from app import db

class Game(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    game_state = db.Column(db.String(9), nullable=False)
    winner = db.Column(db.String(1), nullable=True)

    def __repr__(self):
        return f"Game('{self.game_state}', '{self.winner}')"