from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tic_tac_toe.db'
db = SQLAlchemy(app)

class Game(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    board = db.Column(db.String(9), default='---------')
    turn = db.Column(db.String(1), default='X')

    def __repr__(self):
        return f'Game {self.id}'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start', methods=['GET', 'POST'])
def start_game():
    if request.method == 'POST':
        game = Game()
        db.session.add(game)
        db.session.commit()
        return redirect(url_for('play', game_id=game.id))
    return render_template('start.html')

@app.route('/play/<int:game_id>', methods=['GET', 'POST'])
def play(game_id):
    game = Game.query.get(game_id)
    if request.method == 'POST':
        move = request.form['move']
        board = list(game.board)
        board[int(move)] = game.turn
        game.board = ''.join(board)
        if game.turn == 'X':
            game.turn = 'O'
        else:
            game.turn = 'X'
        db.session.commit()
        return redirect(url_for('play', game_id=game_id))
    return render_template('play.html', game=game)

@app.route('/reset/<int:game_id>')
def reset(game_id):
    game = Game.query.get(game_id)
    game.board = '---------'
    game.turn = 'X'
    db.session.commit()
    return redirect(url_for('play', game_id=game_id))

if __name__ == '__main__':
    app.run(debug=True)