
import pytest

from app.repositories.repository_factory import crear_repositorios
from app.repositories.equipos_sqlite_repository import EquipoSQLiteRepository
from app.repositories.mantenimientos_sqlite_repository import (
    MantenimientoSQLiteRepository
)


def test_crear_repositorios_sqlite_por_defecto(monkeypatch):
    monkeypatch.delenv("DB_ENGINE", raising=False)

    repositorios = crear_repositorios()

    assert isinstance(repositorios["equipo"], EquipoSQLiteRepository)
    assert isinstance(
        repositorios["mantenimiento"],
        MantenimientoSQLiteRepository
    )


def test_crear_repositorios_sqlite_explicito(monkeypatch):
    monkeypatch.setenv("DB_ENGINE", "sqlite")

    repositorios = crear_repositorios()

    assert isinstance(repositorios["equipo"], EquipoSQLiteRepository)
    assert isinstance(
        repositorios["mantenimiento"],
        MantenimientoSQLiteRepository
    )


def test_oracle_pendiente_de_implementacion(monkeypatch):
    monkeypatch.setenv("DB_ENGINE", "oracle")

    with pytest.raises(
        NotImplementedError,
        match="pendientes de implementación"
    ):
        crear_repositorios()


def test_motor_no_soportado(monkeypatch):
    monkeypatch.setenv("DB_ENGINE", "postgresql")

    with pytest.raises(
        ValueError,
        match="Motor de base de datos no soportado"
    ):
        crear_repositorios()
