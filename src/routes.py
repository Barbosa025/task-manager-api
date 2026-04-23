from flask import Blueprint, request, jsonify
import models

routes = Blueprint("routes", __name__)

# Criar tarefa
@routes.route("/tasks", methods=["POST"])
def create():
    data = request.json
    task = models.create_task(data.get("title"))
    return jsonify(task), 201


# Listar tarefas
@routes.route("/tasks", methods=["GET"])
def list_tasks():
    return jsonify(models.get_tasks())


# Atualizar tarefa
@routes.route("/tasks/<int:task_id>", methods=["PUT"])
def update(task_id):
    data = request.json
    task = models.update_task(
        task_id,
        title=data.get("title"),
        done=data.get("done")
    )

    if not task:
        return jsonify({"error": "Tarefa não encontrada"}), 404

    return jsonify(task)


# Deletar tarefa
@routes.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete(task_id):
    success = models.delete_task(task_id)

    if not success:
        return jsonify({"error": "Tarefa não encontrada"}), 404

    return "", 204