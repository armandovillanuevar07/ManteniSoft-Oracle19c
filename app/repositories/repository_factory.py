
import os

from app.repositories.equipos_sqlite_repository import (
    EquipoSQLiteRepository
)
from app.repositories.mantenimientos_sqlite_repository import (
    MantenimientoSQLiteRepository
)


def crear_repositorios(motor=None):
    """Construye los repositorios según el motor configurado."""

    if motor is None:
        motor = os.environ.get("DB_ENGINE", "sqlite")

    motor = motor.lower()

    if motor == "sqlite":
        return {
            "equipo": EquipoSQLiteRepository(),
            "mantenimiento": MantenimientoSQLiteRepository()
        }

    if motor == "oracle":
        raise NotImplementedError(
            "Los repositorios Oracle están pendientes de implementación."
        )

    raise ValueError(
        f"Motor de base de datos no soportado: {motor}"
    )
