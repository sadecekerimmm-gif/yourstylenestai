from flask import Flask
from flask_cors import CORS
from config import Config
from database import db
from routes.auth_routes import auth_routes
from routes.wardrobe_routes import wardrobe_routes
from routes.outfit_routes import outfit_routes

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
CORS(app)

app.register_blueprint(auth_routes)
app.register_blueprint(wardrobe_routes)
app.register_blueprint(outfit_routes)

@app.route("/")
def home():
    return {"name":"YourStyle AI","version":"1.0"}

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(port=5000)