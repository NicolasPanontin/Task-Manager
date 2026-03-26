import json
import os

class Storage:
    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def load_tasks(self):
        """Carrega as tarefas do arquivo JSON. Se não existir ou corrompido, retorna lista vazia."""
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []

    def save_tasks(self, tasks):
        """Salva a lista de tarefas no arquivo JSON de forma segura."""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(tasks, f, ensure_ascii=False, indent=4)
