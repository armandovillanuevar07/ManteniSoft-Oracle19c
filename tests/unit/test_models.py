from datetime import date

import pytest

from app import create_app
from app.models import db, Equipo, Mantenimiento


@pytest.fixture
def equipo():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })

    with app.app_context():
        db.create_all()

        nuevo_equipo = Equipo(
            codigo="EQ-001",
            nombre="Compresora",
            area="Mantenimiento",
            fecha_ultimo_mantenimiento=date(2026, 12, 1),
        )

        db.session.add(nuevo_equipo)
        db.session.flush()

        yield nuevo_equipo

        db.session.remove()
        db.drop_all()
        db.engine.dispose()


def test_mantenimientos_devuelve_tupla(equipo):
    mantenimiento = Mantenimiento(
        equipo_id=equipo.id,
        fecha_programada=date(2026, 12, 20),
        descripcion="Inspección preventiva",
        estado="Pendiente",
    )

    equipo.agregar_mantenimiento(mantenimiento)

    resultado = equipo.mantenimientos

    assert isinstance(resultado, tuple)
    assert len(resultado) == 1
    assert resultado[0] == mantenimiento


def test_agregar_mantenimiento_a_equipo(equipo):
    mantenimiento = Mantenimiento(
        fecha_programada=date(2026, 12, 20),
        descripcion="Inspección preventiva",
        estado="Pendiente",
    )

    equipo.agregar_mantenimiento(mantenimiento)

    assert mantenimiento in equipo.mantenimientos
    assert mantenimiento.equipo is equipo


def test_mantenimientos_no_permite_modificar_coleccion(equipo):
    with pytest.raises(AttributeError):
        equipo.mantenimientos.append(
            Mantenimiento(
                fecha_programada=date(2026, 12, 20),
                descripcion="Inspección preventiva",
                estado="Pendiente",
            )
        )