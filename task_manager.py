from datetime import datetime
from storage import Storage

class TaskManager:
    def __init__(self, storage=None):
        self.storage = storage or Storage()
        self.tasks = self.storage.load_tasks()

    def _get_next_id(self):
        """Gera o próximo ID seguro (max(id) + 1). Não usa len()."""
        if not self.tasks:
            return 1
        return max(task["id"] for task in self.tasks) + 1

    def add_task(self, title):
        """Adiciona uma nova tarefa se não for vazia nem duplicada."""
        title = title.strip()
        if not title:
            raise ValueError("O título da tarefa não pode ser vazio.")
        
        if any(t["titulo"].lower() == title.lower() for t in self.tasks):
            raise ValueError("Já existe uma tarefa com este título.")

        new_task = {
            "id": self._get_next_id(),
            "titulo": title,
            "concluida": False,
            "criada_em": datetime.now().isoformat()
        }
        self.tasks.append(new_task)
        self.storage.save_tasks(self.tasks)
        return new_task

    def list_tasks(self):
        """Retorna tarefas ordenadas: pendentes primeiro, concluídas depois, por ID."""
        return sorted(self.tasks, key=lambda x: (x["concluida"], x["id"]))

    def complete_task(self, task_id):
        """Marca a tarefa identificada pelo id como concluída."""
        for task in self.tasks:
            if task["id"] == task_id:
                if task["concluida"]:
                    raise ValueError("A tarefa já está concluída.")
                task["concluida"] = True
                self.storage.save_tasks(self.tasks)
                return True
        raise ValueError("Tarefa não encontrada.")

    def remove_task(self, task_id):
        """Remove a tarefa identificada pelo ID."""
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                del self.tasks[i]
                self.storage.save_tasks(self.tasks)
                return True
        raise ValueError("Tarefa não encontrada.")
