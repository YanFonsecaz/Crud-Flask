import requests

# URL base da API Flask em execução localmente
BASE_URL = "http://127.0.0.1:5001"

# Lista compartilhada para armazenar IDs de tarefas durante a execução dos testes
tasks = []


def test_create_task():
    """Testa a criação de uma nova tarefa via POST /tasks.

    - Envia dados da nova tarefa (título e descrição) no corpo da requisição em JSON.
    - Valida se a API responde com status code 200 (Sucesso).
    - Valida se a resposta contém a mensagem de confirmação e o ID gerado.
    - Armazena o ID da tarefa na lista 'tasks' para uso nos testes seguintes.
    """
    new_task_data = {
        "title": "Nova tarefa",
        "description": "Descrição da nova tarefa",
    }
    response = requests.post(f"{BASE_URL}/tasks", json=new_task_data)
    assert response.status_code == 200
    response_json = response.json()
    assert "message" in response_json
    assert "id" in response_json

    tasks.append(response_json.get("id"))


def test_get_tasks():
    """Testa a listagem de todas as tarefas via GET /tasks.

    - Faz uma requisição GET para buscar todas as tarefas cadastradas.
    - Valida se a API responde com status code 200.
    - Valida se o JSON contém a lista ('tasks') e a contagem total ('total_tasks').
    """
    response = requests.get(f"{BASE_URL}/tasks")
    assert response.status_code == 200
    response_json = response.json()
    assert "tasks" in response_json
    assert "total_tasks" in response_json


def test_get_task():
    """Testa a busca de uma tarefa específica por ID via GET /tasks/{id_task}.

    - Obtém o ID da primeira tarefa criada nos testes anteriores.
    - Faz a requisição GET passando o ID na URL.
    - Valida se o status code retornado é 200.
    - Valida se os dados retornados correspondem ao ID solicitado.
    """
    if tasks:
        task_id = tasks[0]
        response = requests.get(f"{BASE_URL}/tasks/{task_id}")
        assert response.status_code == 200
        response_json = response.json()
        assert task_id == response_json.get("id")


def test_update_task():
    """Testa a atualização de uma tarefa existente via PUT /tasks/{id_task}.

    - Envia novos valores para os campos 'title', 'description' e 'completed'.
    - Valida se a API responde com status code 200 e confirma a atualização.
    - Realiza uma nova requisição GET na mesma tarefa para certificar que
      as alterações foram persistidas corretamente em memória.
    """
    if tasks:
        task_id = tasks[0]
        payload = {
            "completed": True,
            "description": "Nova descrição",
            "title": "Titulo atualizado",
        }
        response = requests.put(f"{BASE_URL}/tasks/{task_id}", json=payload)
        assert response.status_code == 200
        response_json = response.json()
        assert "message" in response_json

        # Nova requisição para verificar se os dados foram realmente alterados
        response = requests.get(f"{BASE_URL}/tasks/{task_id}")
        assert response.status_code == 200
        response_json = response.json()
        assert response_json.get("title") == payload.get("title")
        assert response_json.get("description") == payload.get("description")
        assert response_json.get("completed") == payload.get("completed")


def test_delete_task():
    """Testa a deleção de uma tarefa via DELETE /tasks/{id_task}.

    - Envia uma requisição DELETE para remover a tarefa pelo ID.
    - Valida se a API responde com status code 200 (sucesso na remoção).
    - Em seguida, tenta buscar novamente a tarefa deletada via GET e valida
      se a API responde com status code 404 (Não encontrada).
    """
    if tasks:
        task_id = tasks[0]
        response = requests.delete(f"{BASE_URL}/tasks/{task_id}")
        assert response.status_code == 200

        # Confirma que a tarefa não existe mais no sistema
        response = requests.get(f"{BASE_URL}/tasks/{task_id}")
        assert response.status_code == 404
