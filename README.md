# Tasks+Auth API

API REST de tareas con autenticación **JWT**. Stack: **FastAPI**, **SQLAlchemy 2.0**, **Pydantic v2**, **Alembic** y **PostgreSQL**.  
Pensada para ejecutarse en **local** con migraciones versionadas y configuración por `.env`.

---

## Características
- CRUD de **tasks** por usuario.
- Registro, login y endpoint `/auth/me` (JWT Bearer).
- Modelado con SQLAlchemy + migraciones Alembic.
- Versionado de rutas: `/api/v1`.
- CORS configurable por `.env`.

---

## Requisitos
- Python **3.12+**
- PostgreSQL **14+** (o Docker)
- (Opcional) Postman / cURL

---

## Estructura del proyecto
```text
.
├─ app/
│  ├─ auth_router.py
│  ├─ tasks_router.py
│  ├─ models.py
│  ├─ schemas.py
│  ├─ deps.py
│  ├─ database.py
│  ├─ config.py
│  └─ main.py
├─ migrations/
│  ├─ env.py
│  └─ versions/
├─ alembic.ini
├─ requirements.txt
├─ .env.example
└─ README.md

1 Clonar y crear entorno
bash
Copiar
Editar
git clone https://github.com/Jair-Kell-Of-Monkeys/Tasks-AuthAPI.git
cd Tasks-AuthAPI

python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS/Linux
# source .venv/bin/activate

pip install -r requirements.txt

2 Variables de entorno
Copia el ejemplo y edita según tu entorno:

bash
Copiar
Editar
# Windows
copy .env.example .env
# macOS/Linux
# cp .env.example .env
Valores típicos (Postgres local):

env
Copiar
Editar
DATABASE_URL=postgresql+psycopg://tasks_user:tasks_pass@localhost:5432/tasks_api
JWT_SECRET=change-this-in-prod-please-32chars-min
API_V1_PREFIX=/api/v1
Si usarás Alembic (recomendado), mantén AUTO_CREATE_TABLES=false.

3 Base de datos
Opción A PostgreSQL local
Crea la BD y el usuario (si no existen):

sql
Copiar
Editar
-- En psql como superusuario (ej: postgres):
-- psql -U postgres -h localhost
CREATE DATABASE tasks_api;
CREATE USER tasks_user WITH PASSWORD 'tasks_pass';
GRANT ALL PRIVILEGES ON DATABASE tasks_api TO tasks_user;

\c tasks_api
ALTER SCHEMA public OWNER TO tasks_user;
GRANT USAGE, CREATE ON SCHEMA public TO tasks_user;
Opción B Docker (solo la DB)
Crea docker-compose.yml en la raíz:

yaml
Copiar
Editar
version: "3.9"
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_DB: tasks_api
      POSTGRES_USER: tasks_user
      POSTGRES_PASSWORD: tasks_pass
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data
volumes:
  pgdata:
Levanta la base:

bash
Copiar
Editar
docker compose up -d db

4 Migraciones (Alembic)
Asegúrate de no tener Base.metadata.create_all(...) en app/main.py.

BD vacía → crear tablas con Alembic:

bash
Copiar
Editar
alembic upgrade head
BD ya con tablas → solo sincronizar estado:

bash
Copiar
Editar
alembic stamp head
Comprobar:

bash
Copiar
Editar
alembic current

5 Ejecutar la API
bash
Copiar
Editar
uvicorn app.main:app --reload
Root: http://127.0.0.1:8000/

Docs (Swagger): http://127.0.0.1:8000/docs


6 Endpoints básicos (cURL)
Registro
bash
Copiar
Editar
curl -X POST http://127.0.0.1:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"demo@mail.com","full_name":"Demo User","password":"12345678"}'
Login (JWT)
bash
Copiar
Editar
curl -X POST http://127.0.0.1:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"demo@mail.com","password":"12345678"}'
Respuesta esperada:

json
Copiar
Editar
{ "access_token": "<JWT>", "token_type": "bearer" }
Perfil (requiere token)
bash
Copiar
Editar
TOKEN="<PEGAR_TOKEN>"
curl http://127.0.0.1:8000/api/v1/auth/me \
  -H "Authorization: Bearer $TOKEN"
Crear task (requiere token)
bash
Copiar
Editar
curl -X POST http://127.0.0.1:8000/api/v1/tasks \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Estudiar FastAPI","description":"CRUD básico","completed":false}'
Listar tasks (requiere token)
bash
Copiar
Editar
curl http://127.0.0.1:8000/api/v1/tasks \
  -H "Authorization: Bearer $TOKEN"
