import os

class Config:
    SECRET_KEY = "yourstyle-secret-key"
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR,"yourstyle.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False