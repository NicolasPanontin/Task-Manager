import pytest
from task_manager import TaskManager
from storage import Storage

@pytest.fixture
def temp_storage(tmp_path):
    file_path = tmp_path / "test_tasks.json"
    return Storage(filename=str(file_path))

@pytest.fixture
def manager(temp_storage):
    return TaskManager(storage=temp_storage)

def test_add_task(manager):
    task = manager.add_task("Estudar Python")
    assert task["id"] == 1
    assert task["titulo"] == "Estudar Python"
    assert task["concluida"] is False
    assert "criada_em" in task
    assert len(manager.tasks) == 1

def test_add_empty_task(manager):
    with pytest.raises(ValueError, match="não pode ser vazio"):
        manager.add_task("   ")

def test_add_duplicate_task(manager):
    manager.add_task("Aprender Pytest")
    with pytest.raises(ValueError, match="Já existe uma tarefa"):
        manager.add_task("aprender pytest")

def test_list_tasks_ordering(manager):
    manager.add_task("Tarefa 1")
    manager.add_task("Tarefa 2")
    manager.add_task("Tarefa 3")
    
    manager.complete_task(1)  # Conclui a primeira
    
    tasks = manager.list_tasks()
    
    # Tarefa 2 e 3 pendentes (primeiro)
    assert tasks[0]["id"] == 2
    assert tasks[1]["id"] == 3
    # Tarefa 1 concluída (por último)
    assert tasks[2]["id"] == 1

def test_complete_task(manager):
    manager.add_task("Estudar")
    manager.complete_task(1)
    
    assert manager.tasks[0]["concluida"] is True

def test_remove_task(manager):
    manager.add_task("Para remover")
    manager.remove_task(1)
    
    assert len(manager.tasks) == 0

def test_remove_nonexistent_task(manager):
    with pytest.raises(ValueError, match="não encontrada"):
        manager.remove_task(999)
