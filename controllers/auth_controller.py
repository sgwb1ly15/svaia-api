from flask import request
from flask_restful import Resource
from services.auth_service import guard

class AuthLogin(Resource):
    def post(self):
        req = request.get_json(force=True)
        username = req.get('username', None)
        password = req.get('password', None)
        user = guard.authenticate(username, password)
        return {'access_token': guard.encode_jwt_token(user), 'user': {'id': user.id, 'username': user.username, 'role': user.role}}, 200
