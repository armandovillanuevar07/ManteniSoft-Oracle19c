
import time
from datetime import date

from app import create_app
from app.models import db, Equipo, Mantenimiento


def test_carga_10000_registros(tmp_path):
    """Mide la inserción y consulta de 10 000 mantenimientos en SQLite."""

    database_path = tmp_path / "performance.db"

    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{database_path}",
    })

    with app.app_context():
        db.drop_all()
        db.create_all()

        equipo = Equipo(
            codigo="EQ-PERF-001",
            nombre="Equipo de prueba de rendimiento",
            area="Pruebas",
            fecha_ultimo_mantenimiento=date(2026, 12, 1),
        )

        db.session.add(equipo)
        db.session.flush()

        cantidad = 10_000

        registros = [
            Mantenimiento(
                equipo_id=equipo.id,
                fecha_programada=date(2027, 1, 1),
                descripcion=f"Mantenimiento de prueba {i}",
                estado="Pendiente",
            )
            for i in range(cantidad)
        ]

        inicio_insercion = time.perf_counter()

        db.session.add_all(registros)
        db.session.commit()

        tiempo_insercion = time.perf_counter() - inicio_insercion

        inicio_consulta = time.perf_counter()

        total = Mantenimiento.query.count()

        tiempo_consulta = time.perf_counter() - inicio_consulta

        assert total == cantidad

        print("\n===== RESULTADOS DE RENDIMIENTO =====")
        print(f"Motor: SQLite")
        print(f"Registros insertados: {cantidad}")
        print(f"Tiempo de insercion: {tiempo_insercion:.4f} segundos")
        print(f"Tiempo de consulta COUNT: {tiempo_consulta:.4f} segundos")
        print("=====================================")

        db.session.remove()
        db.drop_all()
        db.engine.dispose()
