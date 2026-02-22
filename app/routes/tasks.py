from flask import Blueprint, jsonify, request
from app.services import tasks_service
from app.utils.validate_task import validate_task

tasks_bp = Blueprint("tasks", __name__)


@tasks_bp.route("/", methods=["GET"])
def list_tasks():
    try:
        task = tasks_service.list_tasks()
        return jsonify(task), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@tasks_bp.route("/<task_id>", methods=["GET"])
def get_task_by_id(task_id):
    try:
        task = tasks_service.get_task_by_id(task_id)
        return jsonify(task), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@tasks_bp.route("/", methods=["POST"])
def create_task():
    try:
        data = request.get_json()
        error = validate_task(data)
        if error:
            return jsonify({"error": error}), 400
        task = tasks_service.create_task(data)
        return jsonify(task), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@tasks_bp.route("/<task_id>", methods=["PUT"])
def update_task(task_id):
    try:
        data = request.get_json()

        task = tasks_service.update_task(data, task_id)
        return jsonify(task), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@tasks_bp.route("/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    try:
        task = tasks_service.get_task_by_id(task_id)
        if not task:
            return jsonify({"error": "Task not found"}), 404
        tasks_service.delete_task(task_id)
        return {"Sucess": "Deleted task with sucess"}
    except Exception as e:
        return jsonify({"error": str(e)}), 500
