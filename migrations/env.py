# migrations/env.py
from __future__ import annotations

from logging.config import fileConfig
import os
import sys

from alembic import context
from sqlalchemy import engine_from_config, pool

# --- Permitir importar el paquete "app" ---
# (migrations/ está al lado de la carpeta app/, subimos un nivel)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

# --- Importar configuración y metadatos del proyecto ---
from app.config import settings            # lee DATABASE_URL desde .env
from app.database import Base              # Declarative Base (SQLAlchemy 2.0)
import app.models                          # importa modelos para que Alembic los "vea"

# Alembic Config object: lee alembic.ini si lo necesitas
config = context.config

# Logging de Alembic (opcional)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Usar la URL del .env en lugar de la de alembic.ini
# (esto permite no hardcodear credenciales en alembic.ini)
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# Metadatos para autogenerate
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Ejecuta migraciones en modo 'offline' (sin Engine)."""
    url = settings.DATABASE_URL
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,               # detecta cambios de tipo
        compare_server_default=True,     # detecta cambios en server_default
        include_schemas=False,           # usar schema por defecto (public)
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Ejecuta migraciones en modo 'online' (con Engine)."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section) or {},
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            compare_server_default=True,
            include_schemas=False,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
