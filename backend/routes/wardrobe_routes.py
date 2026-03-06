from flask import Blueprint, request, jsonify
from models.wardrobe import Wardrobe
from database import db

wardrobe_routes = Blueprint("wardrobe", __name__)

@wardrobe_routes.route("/wardrobe/add", methods=["POST"])
def add_item():
    data = request.json
    item = Wardrobe(
        user_id=data["user_id"],
        category=data["category"],
        color=data["color"],
        season=data["season"],
        style=data["style"]
    )
    db.session.add(item)
    db.session.commit()
    return jsonify({"status":"added"})

@wardrobe_routes.route("/wardrobe/<user_id>")
def get_items(user_id):
    items = Wardrobe.query.filter_by(user_id=user_id).all()
    return jsonify([i.to_dict() for i in items])