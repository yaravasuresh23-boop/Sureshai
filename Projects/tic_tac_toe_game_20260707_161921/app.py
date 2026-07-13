from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tic_tac_toe.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Game(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    board = db.Column(db.String(9), default='         ')
    turn = db.Column(db.String(1), default='X')

    def __repr__(self):
        return f'Game {self.id}'

@app.route('/')
def index():
    game = Game.query.first()
    if game is None:
        game = Game()
        db.session.add(game)
        db.session.commit()
    return render_template('index.html', game=game)

@app.route('/move', methods=['POST'])
def move():
    game_id = request.form['game_id']
    move = request.form['move']
    game = Game.query.get(game_id)
    board = list(game.board)
    if board[int(move)] == ' ':
        board[int(move)] = game.turn
        game.board = ''.join(board)
        if game.turn == 'X':
            game.turn = 'O'
        else:
            game.turn = 'X'
        db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)