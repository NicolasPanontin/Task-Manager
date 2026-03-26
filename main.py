import sys
from task_manager import TaskManager

def show_menu():
    print("\n--- Gerenciador de Tarefas ---")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Marcar tarefa como concluída")
    print("4. Remover tarefa")
    print("5. Sair")
    print("------------------------------")

def main():
    manager = TaskManager()
    
    while True:
        show_menu()
        choice = input("Escolha uma opção: ").strip()
        
        if choice == '1':
            title = input("Digite o título da tarefa: ").strip()
            try:
                manager.add_task(title)
                print("✅ Tarefa adicionada com sucesso!")
            except ValueError as e:
                print(f"❌ Erro: {e}")
                
        elif choice == '2':
            tasks = manager.list_tasks()
            if not tasks:
                print("📋 Nenhuma tarefa encontrada.")
            else:
                print("\nLista de Tarefas:")
                for task in tasks:
                    status = "[x]" if task["concluida"] else "[ ]"
                    print(f"{status} {task['id']} - {task['titulo']}")
                    
        elif choice == '3':
            try:
                task_id = int(input("Digite o ID da tarefa para concluir: ").strip())
                manager.complete_task(task_id)
                print("✅ Tarefa marcada como concluída!")
            except ValueError as e:
                if "invalid literal" in str(e):
                    print("❌ Erro: Por favor, insira um número válido.")
                else:
                    print(f"❌ Erro: {e}")
                    
        elif choice == '4':
            try:
                task_id = int(input("Digite o ID da tarefa para remover: ").strip())
                confirm = input(f"⚠️  Tem certeza que deseja remover a tarefa {task_id}? (s/n): ").strip().lower()
                if confirm == 's':
                    manager.remove_task(task_id)
                    print("✅ Tarefa removida com sucesso!")
                else:
                    print("🚫 Operação cancelada.")
            except ValueError as e:
                if "invalid literal" in str(e):
                    print("❌ Erro: Por favor, insira um número válido.")
                else:
                    print(f"❌ Erro: {e}")
                    
        elif choice == '5':
            print("Saindo do gerenciador. Até logo! 👋")
            sys.exit(0)
            
        else:
            print("❌ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSaindo do gerenciador. Até logo! 👋")
        sys.exit(0)
