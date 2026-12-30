# Help Desk API

API REST para gerenciamento de chamados de suporte técnico, desenvolvida com Python e FastAPI. Possui autenticação JWT, controle de acesso por perfil, gerenciamento de chamados e comentários, banco de dados PostgreSQL e testes automatizados.

**API publicada:** https://helpdesk-fastapi-4oi4.onrender.com

**Documentação interativa (Swagger):** https://helpdesk-fastapi-4oi4.onrender.com/docs

> **Aviso:** a API está hospedada no plano gratuito do Render. Após um período sem utilização, o serviço pode entrar em suspensão. A primeira requisição depois desse período pode levar aproximadamente um minuto para responder.

## Sobre o projeto

Este projeto é a evolução de um sistema Help Desk desenvolvido anteriormente com Flask. A nova versão foi construída utilizando FastAPI, adotando uma arquitetura de API REST, autenticação JWT, controle de permissões por perfil, testes automatizados e deploy em produção.

A aplicação simula um sistema de atendimento técnico, permitindo que diferentes usuários criem, acompanhem e gerenciem chamados de suporte.

**Versão anterior:** [Help Desk desenvolvido com Flask](https://github.com/Maathe1404/Sistema-Help-Desk)

## Tecnologias utilizadas

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- SQLite
- Pydantic
- JWT (JSON Web Token)
- bcrypt
- pytest
- HTTPX
- Git e GitHub
- Render
- Neon

## Demonstração

A API possui três perfis de acesso, cada um com permissões específicas.

| Perfil | Permissões |
|---|---|
| Cliente | Criar chamados, visualizar seus próprios chamados, editar título e descrição enquanto estiverem abertos e adicionar comentários. |
| Técnico | Visualizar todos os chamados, alterar status, atribuir responsáveis e adicionar comentários. |
| Administrador | Visualizar todos os chamados, alterar status, atribuir responsáveis, excluir chamados, listar e excluir usuários. |

### Contas para demonstração

As contas abaixo estão disponíveis para testar a API publicada.

| Perfil | E-mail | Senha |
|---|---|---|
| Cliente | cliente.demo@example.com | Demo@2026Teste |
| Técnico | tecnico.demo@example.com | Tecnico@2026 |
| Administrador | admin.demo@example.com | Admin@2026 |

### Como testar a API

1. Acesse a [documentação Swagger](https://helpdesk-fastapi-4oi4.onrender.com/docs).
2. Localize `POST /auth/login`.
3. Informe o e-mail e a senha de uma das contas de demonstração.
4. Execute a requisição e copie o `access_token` retornado.
5. Clique em **Authorize** e informe o token.
6. Teste as rotas disponíveis para o perfil autenticado.

## Principais funcionalidades

- Cadastro e consulta de usuários.
- Autenticação com JWT.
- Senhas armazenadas com hash bcrypt.
- Controle de acesso baseado em três perfis: cliente, técnico e administrador.
- Criação, consulta, atualização e exclusão de chamados.
- Atribuição de chamados e atualização de status.
- Sistema de comentários vinculados aos chamados.
- Filtros por status e prioridade.
- Paginação de resultados.
- Validação de dados com Pydantic.
- Testes automatizados com pytest.

## Endpoints

Abaixo estão os principais endpoints da aplicação e seus níveis de acesso.

### Autenticação

| Método | Rota | Acesso | Descrição |
|---|---|---|---|
| POST | `/auth/login` | Público | Autentica o usuário e gera um token JWT. |

### Usuários

| Método | Rota | Acesso | Descrição |
|---|---|---|---|
| POST | `/users/account_create` | Público | Cadastra um novo usuário. |
| GET | `/users/me` | Autenticado | Consulta os dados do próprio usuário. |
| GET | `/users/{id}` | Autenticado | Consulta um usuário pelo ID. |
| GET | `/users/` | Administrador | Lista os usuários cadastrados. |
| DELETE | `/users/{id}` | Administrador | Exclui um usuário. |

### Chamados

| Método | Rota | Acesso | Descrição |
|---|---|---|---|
| POST | `/tickets` | Autenticado | Cria um chamado. |
| GET | `/tickets` | Autenticado | Lista chamados. Clientes visualizam apenas os próprios; técnicos e administradores visualizam todos. |
| GET | `/tickets/{id}` | Conforme perfil | Consulta um chamado específico, respeitando as permissões de acesso. |
| PATCH | `/tickets/{id}` | Conforme perfil | Cliente edita título e descrição enquanto o chamado estiver aberto; técnico e administrador podem alterar status e responsável. |
| DELETE | `/tickets/{id}` | Administrador | Exclui um chamado. |

### Comentários

| Método | Rota | Acesso | Descrição |
|---|---|---|---|
| POST | `/tickets/{id}/comments` | Dono do chamado, técnico ou administrador | Adiciona um comentário ao chamado. |
| GET | `/tickets/{id}/comments` | Dono do chamado, técnico ou administrador | Lista os comentários do chamado. |

A documentação Swagger apresenta os parâmetros, formatos de requisição e respostas de cada endpoint.

## Segurança e testes

A aplicação utiliza mecanismos de autenticação, autorização e validação para proteger os dados:

- Autenticação por tokens JWT.
- Senhas protegidas com hash bcrypt.
- Autorização baseada em perfis de usuário.
- Validação de dados com Pydantic.
- Verificação de permissões para acesso e alteração dos chamados.
- Variáveis sensíveis armazenadas em arquivo `.env`, fora do controle de versão.

Os testes automatizados foram desenvolvidos com pytest e HTTPX, utilizando um banco SQLite em memória separado do banco de produção.

**Resultado dos testes: 12 testes aprovados.**

Para executar os testes localmente:

```bash
pytest
```

## Executar localmente

### 1. Clonar o repositório

```bash
git clone https://github.com/Maathe1404/helpdesk-fastapi.git
```

### 2. Entrar na pasta do projeto

```bash
cd helpdesk-fastapi
```

### 3. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 4. Ativar o ambiente virtual

No Windows:

```cmd
.\.venv\Scripts\activate
```

### 5. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 6. Configurar as variáveis de ambiente

Crie uma cópia do arquivo `.env.example` com o nome `.env`.

No Windows:

```cmd
copy .env.example .env
```

Configure as variáveis no arquivo `.env`:

```env
DATABASE_URL=sqlite:///./helpdesk.db
SECRET_KEY=sua_chave_secreta
```

Utilize uma chave secreta própria para o ambiente local. Não compartilhe seu arquivo `.env`.

### 7. Executar a aplicação

```bash
uvicorn app.main:app --reload
```

A aplicação estará disponível em:

- API: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

### 8. Executar os testes

```bash
pytest
```

## Estrutura do projeto

```text
helpdesk-fastapi/
│
├── app/
│   ├── __init__.py
│   ├── auth.py
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   │
│   └── routers/
│       ├── auth.py
│       ├── tickets.py
│       └── users.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_tickets.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Próximos passos

Possíveis evoluções para versões futuras:

- Implementação de notificações por e-mail para atualizações de chamados.
- Integração com serviços externos.
- Criação de uma interface frontend.
- Integração com inteligência artificial para sugerir prioridades ou resumir históricos de chamados.

## Autor

**Matheus Henrique Silva**

- GitHub: https://github.com/Maathe1404
- LinkedIn: https://linkedin.com/in/matheus-henrique-silva-751735340/