import os

from app.database.db_config import obtener_database_url


BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "clave-desarrollo-manteni-soft"
    )

    DB_ENGINE = os.environ.get(
        "DB_ENGINE",
        "sqlite"
    ).lower()

    SQLALCHEMY_DATABASE_URI = (
        obtener_database_url()
        if DB_ENGINE == "sqlite"
        else None
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False


class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True


class ProductionConfig(Config):
    DEBUG = False
    TESTING = False