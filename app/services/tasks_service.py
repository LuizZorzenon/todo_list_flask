from .firestore_client import get_db


COLLECTION = "tasks"


def create_task(data: dict):
    try:
        db = get_db()
        doc_ref = db.collection(COLLECTION).document()
        doc_ref.set(data)
        return {"id": doc_ref.id, **data}
    except Exception as e:
        raise Exception(f"Error creating the task: {str(e)}")


def get_task_by_id(task_id: str):
    try:
        db = get_db()
        doc = db.collection(COLLECTION).document(task_id).get()
        if not doc.exists:
            return None
        return {"id": doc.id, **doc.to_dict()}
    except Exception as e:
        raise Exception(f"Error in get task: {str(e)}")


def get_task():
    try:
        db = get_db()
        doc = db.collection(COLLECTION).stream()
        return [{"id": docs.id, **docs.to_dict()} for docs in doc]
    except Exception as e:
        raise Exception(f"Error in get tasks: {str(e)}")


def update_task(data: dict, task_id: str):
    try:
        db = get_db()
        db.collection(COLLECTION).document(task_id).update(data)
        return get_task_by_id(task_id)
    except Exception as e:
        raise Exception(f"Error updating task: {str(e)}")


def delete_task(task_id: str):
    try:
        db = get_db()
        db.collection(COLLECTION).document(task_id).delete()
        return {"Sucess": "Deleted task with sucess"}
    except Exception as e:
        raise Exception(f"Error deleting the task: {str(e)}")
