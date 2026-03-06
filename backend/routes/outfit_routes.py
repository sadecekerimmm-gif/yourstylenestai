from flask import Blueprint, request, jsonify
from models.wardrobe import Wardrobe
from ai.outfit_generator import generate_outfit

outfit_routes = Blueprint("outfit", __name__)

@outfit_routes.route("/generate", methods=["POST"])
def generate():
    data = request.json
    items = Wardrobe.query.filter_by(user_id=data["user_id"]).all()
    wardrobe = [i.to_dict() for i in items]
    outfit = generate_outfit(wardrobe)
    return jsonify(outfit)