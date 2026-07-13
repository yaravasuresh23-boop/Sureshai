from app import db

class QRCode(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    url = db.Column(db.String(100), nullable=False)
    qr_code = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f"QRCode('{self.url}', '{self.qr_code}')"