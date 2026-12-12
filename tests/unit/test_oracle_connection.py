
import sys
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from app.database.oracle_connection import (
    crear_conexion_oracle,
    cerrar_conexion_oracle
)


def test_crear_conexion_sin_credenciales(monkeypatch):
    monkeypatch.delenv("ORACLE_USER", raising=False)
    monkeypatch.delenv("ORACLE_PASSWORD", raising=False)

    with pytest.raises(
        ValueError,
        match="Debe configurar ORACLE_USER y ORACLE_PASSWORD."
    ):
        crear_conexion_oracle()


def test_crear_conexion_oracle_correctamente(monkeypatch):
    monkeypatch.setenv("ORACLE_USER", "admin")
    monkeypatch.setenv("ORACLE_PASSWORD", "clave123")
    monkeypatch.setenv("ORACLE_HOST", "localhost")
    monkeypatch.setenv("ORACLE_PORT", "1521")
    monkeypatch.setenv("ORACLE_SERVICE", "ORCLPDB1")

    conexion = Mock()
    conectar = Mock(return_value=conexion)

    controlador_falso = SimpleNamespace(connect=conectar)
    monkeypatch.setitem(sys.modules, "oracledb", controlador_falso)

    resultado = crear_conexion_oracle()

    assert resultado is conexion
    conectar.assert_called_once_with(
        user="admin",
        password="clave123",
        dsn="localhost:1521/ORCLPDB1"
    )


def test_cerrar_conexion_oracle_correctamente():
    conexion = Mock()

    cerrar_conexion_oracle(conexion)

    conexion.close.assert_called_once()


def test_cerrar_conexion_oracle_nula():
    cerrar_conexion_oracle(None)
