
import os

from flask import Flask

from app.models import db
from app.repositories.repository_factory import crear_repositorios
from app.services.equipos_service import EquipoService
from app.services.mantenimientos_service import MantenimientoService


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)

    environment = os.environ.get("FLASK_ENVIRONMENT", "development")

    if environment == "production":
        app.config.from_object("config.ProductionConfig")
    elif environment == "testing":
        app.config.from_object("config.TestingConfig")
    else:
        app.config.from_object("config.DevelopmentConfig")

    if test_config is not None:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)

    motor = app.config.get(
        "DB_ENGINE",
        os.environ.get("DB_ENGINE", "sqlite")
    ).lower()

    if motor == "sqlite":
        db.init_app(app)

    repositorios = crear_repositorios(motor=motor)

    app.extensions["equipo_service"] = EquipoService(
        repository=repositorios["equipo"]
    )

    app.extensions["mantenimiento_service"] = MantenimientoService(
        mantenimiento_repository=repositorios["mantenimiento"],
        equipo_repository=repositorios["equipo"]
    )

    from app.routes import main
    app.register_blueprint(main)

    if motor == "sqlite":
        with app.app_context():
            db.create_all()

    return app
