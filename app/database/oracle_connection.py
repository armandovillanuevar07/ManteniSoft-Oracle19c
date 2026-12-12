
import os


def crear_conexion_oracle():
    """
    Crea una conexión directa con Oracle Database.
    Requiere instalar python-oracledb y configurar
    las variables de entorno correspondientes.
    """
    usuario = os.environ.get("ORACLE_USER")
    password = os.environ.get("ORACLE_PASSWORD")
    host = os.environ.get("ORACLE_HOST", "localhost")
    puerto = os.environ.get("ORACLE_PORT", "1521")
    servicio = os.environ.get("ORACLE_SERVICE", "ORCLPDB1")

    if not usuario or not password:
        raise ValueError(
            "Debe configurar ORACLE_USER y ORACLE_PASSWORD."
        )

    import oracledb

    dsn = f"{host}:{puerto}/{servicio}"

    return oracledb.connect(
        user=usuario,
        password=password,
        dsn=dsn
    )


def cerrar_conexion_oracle(conexion):
    """Cierra una conexión Oracle si existe."""
    if conexion is not None:
        conexion.close()
