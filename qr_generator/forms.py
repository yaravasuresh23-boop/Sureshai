from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField

class QRCodeForm(FlaskForm):
    data = StringField("Data")
    submit = SubmitField("Generate QR Code")