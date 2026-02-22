import firebase_admin
from firebase_admin import credentials, firestore
from app.config.config import CONFIG


def get_db():
    if not firebase_admin._apps:
        cred = credentials.Certificate(CONFIG.DB_CREDENTIAL)
        firebase_admin.initialize_app(cred)
    return firestore.client()
