# To-Do List CLI e Web

Um gerenciador de tarefas simples, limpo e profissional construído em Python. 
Possui duas interfaces independentes, mas baseadas no mesmo modelo e núcleo de negócio:
- **CLI (Linha de Comando):** Interação direta e amigável no terminal.
- **Web App (Flask):** Interface gráfica limpa, estilizada e acessível via navegador.

Ambas as interfaces compartilham as mesmas regras de negócio rigorosas desenvolvidas estritamente no pacote base sem recriações externas, reaproveitando persistência local de `tasks.json`.

## Funcionalidades Principais

- **Adicionar tarefa:** Registra novas tarefas (com restrições a nomes rasos e cópias idênticas).
- **Listar tarefas:** Tarefas pendentes ficam acima visíveis; concluídas ao fundo. Tudo perfeitamente ordenado pelo tempo do ID de maneira local e veloz.
- **Marcar como concluída:** Permite despachar a tarefa alterando seu status.
- **Remover tarefa:** Exclui a tarefa. Na versão Web possui um alarme em JS protegendo o acionamento indesejado; no terminal solicita prompt manual.
- **Persistência de Dados Local:** Salva ativamente em `tasks.json`. Tolerância a abstenção de dados e reloads ininterruptos.

## Requisitos

- Python 3.8+
- Pytest (apenas para rodar a suíte de provas)
- Flask (apenas para injetar o front Web)

---

## 🚀 Como Executar a Versão CLI (Terminal)

1. Entre no repositório com seu terminal.
2. Certifique-se de preencher requisitos se desejar rodar provas, senão vá direto:

```bash
python main.py
```
Siga o menu interativo com as opções numéricas.

---

## 🌐 Como Executar a Versão Web (Navegador)

1. Instale as dependências (preferencialmente atreladas ao seu Venv):

```bash
pip install flask
```

2. Execute o motor do backend hospedado localmente:

```bash
python web_app.py
```

3. Acesse em seu navegador via: **http://localhost:5000**

---

## Testando o Motor Base de Negócios

Apesar das duas pontas visuais, a lógica é base unificada atrelada à API restrita do `pytest`.

```bash
pip install pytest
pytest tests/
```

## Estrutura do Projeto

- `main.py`: Entrada CLI controlando os menus no terminal original.
- `web_app.py`: Nova entrada Flask que espelha conexões para Web.
- `templates/index.html`: A marcação com CSS e renderização Jinja2 servindo os dados no Front.
- `task_manager.py`: O invólucro (Business rules) onde as barreiras do banco nascem.
- `storage.py`: Camada de salvamento agnóstica para arquivos texto.
- `tests/`: Baterias test-driven garantindo blindagem contra quebras.
