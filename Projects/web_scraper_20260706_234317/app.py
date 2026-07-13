from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from bs4 import BeautifulSoup
import requests

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///web_scraper.db"
db = SQLAlchemy(app)

class WebScraper(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    url = db.Column(db.String(200), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f"Webscraper('{self.url}', '{self.title}')"

@app.before_first_request
def create_tables():
    db.create_all()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form.get("url")
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.text
        content = soup.get_text()
        new_scraper = WebScraper(url=url, title=title, content=content)
        db.session.add(new_scraper)
        db.session.commit()
    return render_template("index.html")

@app.route("/scraped_data")
def scraped_data():
    scrapers = WebScraper.query.all()
    return render_template("scraped_data.html", scrapers=scrapers)

if __name__ == "__main__":
    app.run(debug=True)