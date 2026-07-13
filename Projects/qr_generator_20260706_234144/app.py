from flask import Flask, render_template, request, send_file
from urllib.parse import urlparse
from pyqrcode import create
import os
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db = SQLAlchemy(app)

class QRCode(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    url = db.Column(db.String(100), nullable=False)
    qr_code = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f"QRCode('{self.url}', '{self.qr_code}')"

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    url = request.form["url"]
    qr_code = create(url)
    qr_code.png(f"assets/images/qr_code.png", scale=6)
    qr_code_obj = QRCode(url=url, qr_code="qr_code.png")
    db.session.add(qr_code_obj)
    db.session.commit()
    return send_file("assets/images/qr_code.png", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)