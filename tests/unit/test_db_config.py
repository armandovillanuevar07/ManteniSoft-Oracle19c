
import pytest

from app.database.db_config import obtener_database_url


def test_obtener_url_sqlite_por_defecto(monkeypatch):
    monkeypatch.delenv("DB_ENGINE", raising=False)
    monkeypatch.delenv("DATABASE_URL", raising=False)

    url = obtener_database_url()

    assert url == "sqlite:///manteni_soft.db"


def test_obtener_url_sqlite_personalizada(monkeypatch):
    monkeypatch.setenv("DB_ENGINE", "sqlite")
    monkeypatch.setenv(
        "DATABASE_URL",
        "sqlite:///pruebas.db"
    )

    url = obtener_database_url()

    assert url == "sqlite:///pruebas.db"


def test_obtener_url_oracle_correctamente(monkeypatch):
    monkeypatch.setenv("DB_ENGINE", "ORACLE")
    monkeypatch.setenv("ORACLE_USER", "usuario prueba")
    monkeypatch.setenv("ORACLE_PASSWORD", "clave@123")
    monkeypatch.setenv("ORACLE_HOST", "localhost")
    monkeypatch.setenv("ORACLE_PORT", "1521")
    monkeypatch.setenv("ORACLE_SERVICE", "ORCLPDB1")

    url = obtener_database_url()

    assert url == (
        "oracle+oracledb://usuario+prueba:clave%40123"
        "@localhost:1521/?service_name=ORCLPDB1"
    )


def test_obtener_url_oracle_sin_credenciales(monkeypatch):
    monkeypatch.setenv("DB_ENGINE", "oracle")
    monkeypatch.delenv("ORACLE_USER", raising=False)
    monkeypatch.delenv("ORACLE_PASSWORD", raising=False)

    with pytest.raises(
        ValueError,
        match="Debe configurar ORACLE_USER y ORACLE_PASSWORD."
    ):
        obtener_database_url()


def test_obtener_url_motor_no_soportado(monkeypatch):
    monkeypatch.setenv("DB_ENGINE", "mysql")

    with pytest.raises(
        ValueError,
        match="Motor de base de datos no soportado: mysql"
    ):
        obtener_database_url()
