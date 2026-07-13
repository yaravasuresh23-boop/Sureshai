from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portfolio.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200), nullable=False)
    link = db.Column(db.String(200), nullable=False)


class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)


with app.app_context():
    db.create_all()


@app.route('/')
def index():
    projects = Project.query.all()
    skills = Skill.query.all()
    return render_template('index.html', projects=projects, skills=skills)


@app.route('/add_project', methods=['GET', 'POST'])
def add_project():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        link = request.form['link']
        project = Project(title=title, description=description, link=link)
        db.session.add(project)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_project.html')


@app.route('/add_skill', methods=['GET', 'POST'])
def add_skill():
    if request.method == 'POST':
        name = request.form['name']
        skill = Skill(name=name)
        db.session.add(skill)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_skill.html')


if __name__ == '__main__':
    app.run(debug=True)