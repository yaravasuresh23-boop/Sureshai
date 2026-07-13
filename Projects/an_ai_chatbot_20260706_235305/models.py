from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Intent(db.Model):
	id = db.Column(db.Integer, primary_key=True)
	tag = db.Column(db.String(100), nullable=False)
	patterns = db.Column(db.String(1000), nullable=False)
	responses = db.Column(db.String(1000), nullable=False)

	def __repr__(self):
		return f'Intent("{self.tag}", "{self.patterns}", "{self.responses}")'

class Message(db.Model):
	id = db.Column(db.Integer, primary_key=True)
	message = db.Column(db.String(1000), nullable=False)
	response = db.Column(db.String(1000), nullable=False)

	def __repr__(self):
		return f'Message("{self.message}", "{self.response}")'