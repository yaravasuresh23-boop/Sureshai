from flask import Flask, render_template, request, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SECRET_KEY"] = "secret_key"
db = SQLAlchemy(app)


class Game(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    game_state = db.Column(db.String(9), nullable=False)
    winner = db.Column(db.String(1), nullable=True)

    def __repr__(self):
        return f"Game('{self.game_state}', '{self.winner}')"


with app.app_context():
    db.create_all()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        game_state = ""
        for i in range(9):
            if request.form.get(f"cell_{i}") is not None:
                game_state += request.form.get(f"cell_{i}")
            else:
                game_state += ""
        game = Game(game_state=game_state)
        db.session.add(game)
        db.session.commit()
    games = Game.query.all()
    return render_template("index.html", games=games)


@app.route("/play/<int:game_id>")
def play(game_id):
    game = Game.query.get(game_id)
    if game is None:
        return redirect(url_for("index"))
    return render_template("play.html", game_id=game_id, game_state=game.game_state)


@app.route("/update/<int:game_id>", methods=["POST"])
def update(game_id):
    game = Game.query.get(game_id)
    if game is None:
        return redirect(url_for("index"))
    game_state = ""
    for i in range(9):
        if request.form.get(f"cell_{i}") is not None:
            game_state += request.form.get(f"cell_{i}")
        else:
            game_state += ""
    game.game_state = game_state
    winner = check_winner(game_state)
    if winner is not None:
        game.winner = winner
    db.session.commit()
    return redirect(url_for("play", game_id=game_id))


def check_winner(game_state):
    winning_combinations = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
    for combination in winning_combinations:
        if game_state[combination[0]] == game_state[combination[1]] == game_state[combination[2]] != "":
            return game_state[combination[0]]
    return None


if __name__ == "__main__":
    app.run(debug=True)