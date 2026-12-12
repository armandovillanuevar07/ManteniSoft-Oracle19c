
from datetime import date

import pytest

from app import create_app
from app.models import db, Equipo as EquipoModel
from app.domain.equipo import Equipo
from app.repositories.equipos_sqlite_repository import EquipoSQLiteRepository


@pytest.fixture
def repositorio():
    app = create_app({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
    })

    with app.app_context():
        db.create_all()
        yield EquipoSQLiteRepository()
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


def test_listar_ordenados(repositorio):
    db.session.add_all([
        EquipoModel(
            codigo='EQ-002',
            nombre='Bomba',
            area='Producción',
            fecha_ultimo_mantenimiento=date(2026, 12, 1)
        ),
        EquipoModel(
            codigo='EQ-001',
            nombre='Compresora',
            area='Mantenimiento',
            fecha_ultimo_mantenimiento=date(2026, 12, 2)
        )
    ])
    db.session.commit()

    resultado = repositorio.listar_ordenados()

    assert [equipo.codigo for equipo in resultado] == [
        'EQ-001', 'EQ-002'
    ]
    assert all(isinstance(equipo, Equipo) for equipo in resultado)


def test_contar(repositorio):
    assert repositorio.contar() == 0

    db.session.add(EquipoModel(
        codigo='EQ-003',
        nombre='Motor',
        area='Producción',
        fecha_ultimo_mantenimiento=date(2026, 12, 1)
    ))
    db.session.commit()

    assert repositorio.contar() == 1


def test_obtener_por_id(repositorio):
    equipo_model = EquipoModel(
        codigo='EQ-004',
        nombre='Turbina',
        area='Energía',
        fecha_ultimo_mantenimiento=date(2026, 12, 1)
    )
    db.session.add(equipo_model)
    db.session.commit()

    resultado = repositorio.obtener_por_id(equipo_model.id)

    assert isinstance(resultado, Equipo)
    assert resultado.codigo == 'EQ-004'


def test_obtener_por_id_inexistente(repositorio):
    assert repositorio.obtener_por_id(999) is None


def test_registrar(repositorio):
    equipo = Equipo(
        id=None,
        codigo='EQ-005',
        nombre='Generador',
        area='Energía',
        fecha_ultimo_mantenimiento=date(2026, 12, 1)
    )

    resultado = repositorio.registrar(equipo)

    assert isinstance(resultado, Equipo)
    assert resultado.id is not None
    assert resultado.codigo == 'EQ-005'
    assert repositorio.contar() == 1
