from flask import request
from flask_restful import Resource
import flask_praetorian
import services.api_service as svc

class RecursoList(Resource):
    @flask_praetorian.auth_required
    def get(self):
        user = flask_praetorian.current_user()
        return svc.get_recursos(user.id), 200

    @flask_praetorian.auth_required
    def post(self):
        user = flask_praetorian.current_user()
        data = request.get_json()
        if not data or 'contenido' not in data:
            return {"error": "Falta contenido"}, 400
        return svc.create_recurso(user.id, data['contenido']), 201

class RecursoDetail(Resource):
    @flask_praetorian.auth_required
    def delete(self, rec_id):
        user = flask_praetorian.current_user()
        if svc.delete_recurso(user.id, rec_id):
            return {"msg": "Eliminado"}, 200
        return {"error": "No autorizado o no encontrado"}, 403
