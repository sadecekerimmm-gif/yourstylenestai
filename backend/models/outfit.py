from database import db

class Outfit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    top = db.Column(db.String(100))
    bottom = db.Column(db.String(100))
    shoes = db.Column(db.String(100))
    rating = db.Column(db.Integer)

    def to_dict(self):
        return {
            "top": self.top,
            "bottom": self.bottom,
            "shoes": self.shoes,
            "rating": self.rating
        }