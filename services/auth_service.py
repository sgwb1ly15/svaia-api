from models import db
from models.user_model import User
import flask_praetorian

guard = flask_praetorian.Praetorian()

def init_users():
    if not User.query.filter_by(username="admin").first():
        admin = User(username="admin", role="admin")
        admin.password = guard.hash_password("admin123")
        db.session.add(admin)
    if not User.query.filter_by(username="user1").first():
        u1 = User(username="user1", role="user")
        u1.password = guard.hash_password("user123")
        db.session.add(u1)
    db.session.commit()
