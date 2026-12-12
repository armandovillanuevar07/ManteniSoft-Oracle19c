
import os
from urllib.parse import quote_plus


def obtener_database_url():
    """
    Obtiene la URL de conexión según el motor configurado.
    SQLite es el motor predeterminado.
    Oracle queda preparado para la futura migración.
    """
    motor = os.environ.get("DB_ENGINE", "sqlite").lower()

    if motor == "sqlite":
        return os.environ.get(
            "DATABASE_URL",
            "sqlite:///manteni_soft.db"
        )

    if motor == "oracle":
        usuario = quote_plus(os.environ.get("ORACLE_USER", ""))
        password = quote_plus(os.environ.get("ORACLE_PASSWORD", ""))
        host = os.environ.get("ORACLE_HOST", "localhost")
        puerto = os.environ.get("ORACLE_PORT", "1521")
        servicio = os.environ.get("ORACLE_SERVICE", "ORCLPDB1")

        if not usuario or not password:
            raise ValueError(
                "Debe configurar ORACLE_USER y ORACLE_PASSWORD."
            )

        return (
            f"oracle+oracledb://{usuario}:{password}"
            f"@{host}:{puerto}/?service_name={servicio}"
        )

    raise ValueError(f"Motor de base de datos no soportado: {motor}")
