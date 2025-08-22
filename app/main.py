from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from .auth_router import router as auth_router
from .tasks_router import router as tasks_router
from .config import settings, cors_origins
from .errors import install_exception_handlers
from .logging_conf import setup_logging

# logging
log = setup_logging()

# Para desarrollo: crea tablas automáticamente (cuando migremos a Alembic se quita)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Tasks+Auth API",
    version="1.0.0",
    description="API de ejemplo con autenticación y CRUD de tareas",
)

# CORS
origins = cors_origins()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins if origins else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Handlers globales
install_exception_handlers(app)

# Versionado
prefix = settings.API_V1_PREFIX
app.include_router(auth_router, prefix=prefix)
app.include_router(tasks_router, prefix=prefix)

@app.get("/", tags=["root"])
def root():
    return {"message": "Tasks+Auth API is running"}
