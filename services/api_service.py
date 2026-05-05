from models import db
from models.resource_model import Recurso

def get_recursos(user_id):
    recs = Recurso.query.filter_by(user_id=user_id).all()
    return [{"id": r.id, "contenido": r.contenido} for r in recs]

def create_recurso(user_id, contenido):
    r = Recurso(contenido=contenido, user_id=user_id)
    db.session.add(r)
    db.session.commit()
    return {"id": r.id, "contenido": r.contenido}

def delete_recurso(user_id, rec_id):
    r = db.session.get(Recurso, rec_id)
    if r and r.user_id == user_id:
        db.session.delete(r)
        db.session.commit()
        return True
    return False
