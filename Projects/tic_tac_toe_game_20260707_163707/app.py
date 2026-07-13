from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
db = SQLAlchemy(app)

class Game(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    player_turn = db.Column(db.String(10), default="X")
    board = db.Column(db.String(9), default="---------")
    winner = db.Column(db.String(10), default=None)

    def __init__(self):
        self.player_turn = "X"
        self.board = "---------"
        self.winner = None

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/new_game", methods=["POST"])
def new_game():
    game = Game()
    db.session.add(game)
    db.session.commit()
    return redirect(url_for("play", game_id=game.id))

@app.route("/play/<int:game_id>", methods=["GET", "POST"])
def play(game_id):
    game = Game.query.get(game_id)
    if request.method == "POST":
        move = request.form["move"]
        board = list(game.board)
        board[int(move)] = game.player_turn
        game.board = "".join(board)
        if check_win(board):
            game.winner = game.player_turn
        else:
            game.player_turn = "O" if game.player_turn == "X" else "X"
        db.session.commit()
        if game.winner:
            return redirect(url_for("winner", game_id=game_id))
        else:
            return redirect(url_for("play", game_id=game_id))
    return render_template("play.html", game=game)

def check_win(board):
    wins = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
    for win in wins:
        if board[win[0]] == board[win[1]] == board[win[2]] != "-":
            return True
    return False

@app.route("/winner/<int:game_id>")
def winner(game_id):
    game = Game.query.get(game_id)
    return render_template("winner.html", game=game)

@app.route("/delete/<int:game_id>")
def delete(game_id):
    game = Game.query.get(game_id)
    db.session.delete(game)
    db.session.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)