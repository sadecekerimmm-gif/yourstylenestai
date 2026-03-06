from database import db

class Wardrobe(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    category = db.Column(db.String(50))
    color = db.Column(db.String(50))
    season = db.Column(db.String(20))
    style = db.Column(db.String(50))

    def to_dict(self):
        return {
            "id": self.id,
            "category": self.category,
            "color": self.color,
            "season": self.season,
            "style": self.style
        }