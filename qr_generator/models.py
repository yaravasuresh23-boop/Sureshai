from app import db

class QRCode(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f"QRCode('{self.data}')"