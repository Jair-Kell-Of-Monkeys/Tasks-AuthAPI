# app/logging_conf.py
import logging
from logging.config import dictConfig

def setup_logging() -> logging.Logger:
    dictConfig({
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "default": {"format": "%(levelname)s %(asctime)s %(name)s - %(message)s"}
        },
        "handlers": {
            "console": {"class": "logging.StreamHandler", "formatter": "default"}
        },
        "loggers": {
            "uvicorn.error": {"level": "INFO"},
            "uvicorn.access": {"level": "INFO"},
            "app": {"handlers": ["console"], "level": "INFO", "propagate": False},
        },
    })
    return logging.getLogger("app")
