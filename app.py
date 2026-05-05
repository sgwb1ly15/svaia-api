import os
from flask import Flask
from flask_cors import CORS
from flask_restful import Api
from models import db
from models.user_model import User
from services.auth_service import guard, init_users
from controllers.auth_controller import AuthLogin
from controllers.api_controllers import RecursoList, RecursoDetail

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "super-secret-jwt-key")
app.config["JWT_ACCESS_LIFESPAN"] = {"hours": 24}
app.config["JWT_REFRESH_LIFESPAN"] = {"days": 30}

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////home/sgwb1ly152/svaia-api/database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# CORS: acepta peticiones del frontend web (y del mismo servidor internamente)
CORS(app, resources={r"/api/*": {"origins": [
    "https://sgwb1ly15.pythonanywhere.com",
    "https://sgwb1ly152.pythonanywhere.com"
]}}, allow_headers=["Authorization", "Content-Type"])
db.init_app(app)
guard.init_app(app, User)

api = Api(app)
api.add_resource(AuthLogin, '/api/auth/login')
api.add_resource(RecursoList, '/api/recursos')
api.add_resource(RecursoDetail, '/api/recursos/<int:rec_id>')

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        init_users()
    app.run(host="0.0.0.0", port=5001, debug=True)
