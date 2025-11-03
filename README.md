# Projeto Django simples para cadastro de filmes

## Rotas principais

- `/` — Lista todos os filmes
- `/novo/` — Cadastrar novo filme
- `/filme/<id>/` — Detalhes do filme
- `/editar/<id>/` — Editar filme
- `/deletar/<id>/` — Excluir filme
- `/admin/` — Admin do Django

## Prints das telas

### Listagem de filmes
![Listar](prints/listar.png)

### Cadastro de filme
![Cadastrar](prints/cadastrar.png)

### Detalhe do filme
![Detalhar](prints/detalhar.png)

### Edição de filme
![Editar](prints/editar.png)

## Como rodar

1. Ative o ambiente virtual:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```
2. Instale as dependências:
   ```powershell
   pip install django
   ```
3. Rode as migrações:
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```
4. Inicie o servidor:
   ```powershell
   python manage.py runserver
   ```
5. Acesse http://127.0.0.1:8000/
