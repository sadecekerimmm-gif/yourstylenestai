from flask import Blueprint, request, jsonify
from models.user import User
from database import db

auth_routes = Blueprint("auth", __name__)

@auth_routes.route("/register", methods=["POST"])
def register():
    data = request.json
    user = User(username=data["username"], password=data["password"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"status":"registered"})

@auth_routes.route("/login", methods=["POST"])
def login():
    data = request.json
    user = User.query.filter_by(username=data["username"]).first()
    if user and user.password == data["password"]:
        return jsonify({"status":"ok","user":user.to_dict()})
    return jsonify({"status":"error"})