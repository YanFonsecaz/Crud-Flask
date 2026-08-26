from flask import Flask, jsonify, request

from models.task import Task

app = Flask(__name__)

tasks = []
task_id_control = 1


@app.route("/tasks", methods=["POST"])
def create_task():

    global task_id_control
    # Responsável por pegar as informações enviadas pelo cliente
    data = request.get_json()
    new_task = Task(
        id=task_id_control,
        title=data.get("title", ""),
        description=data.get("description", ""),
    )
    task_id_control += 1
    tasks.append(new_task)

    return jsonify({"message": "Nova tarefa criada com sucesso", "id": new_task.id})


@app.route("/tasks", methods=["GET"])
def get_tasks():
    task_list = [task.to_dict() for task in tasks]
    output = {"tasks": task_list, "total_tasks": len(task_list)}
    return jsonify(output)


# Para pegar a task pelo ID específico, coloque entre <> o tipo do parâmetro
# e seu nome, permitindo utilizá-lo como argumento dentro da função.
@app.route("/tasks/<int:id_task>", methods=["GET"])
def get_task(id_task):

    for t in tasks:
        if t.id == id_task:
            return jsonify(t.to_dict())
    return jsonify({"message": "Não foi possivel encontrar atividade"}), 404


@app.route("/tasks/<int:id_task>", methods=["PUT"])
def update_task(id_task):
    task = None
    for t in tasks:
        if t.id == id_task:
            task = t
            break
    if task is None:
        return jsonify({"message": "Não foi possivel encontrar a atividade"}), 404

    # Pega as informaçoes enviada pelo cliente e atualiza os dados
    data = request.get_json()
    task.title = data.get("title")
    task.description = data.get("description")
    task.completed = data.get("completed")
    return jsonify({"message": "Tarefa atualizada com sucesso!"}), 200


@app.route("/tasks/<int:id_task>", methods=["DELETE"])
def delete_task(id_task):
    task = None
    for t in tasks:
        if t.id == id_task:
            task = t
            break

    if not task:
        return jsonify({"message": "Não foi possivel encontrar a atividade"}), 404

    tasks.remove(task)
    return jsonify({"message": "Tarefa deletada com sucesso"}), 200


if __name__ == "__main__":
    app.run(port=5001, debug=True)
