
from datetime import date, timedelta

import pytest

from app import create_app
from app.models import (
    db,
    Equipo as EquipoModel,
    Mantenimiento as MantenimientoModel,
    ESTADO_PENDIENTE,
    ESTADO_COMPLETADO
)
from app.domain.mantenimiento import Mantenimiento
from app.repositories.mantenimientos_sqlite_repository import (
    MantenimientoSQLiteRepository
)


@pytest.fixture
def repositorio():
    app = create_app({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
    })

    with app.app_context():
        db.create_all()
        yield MantenimientoSQLiteRepository()
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


@pytest.fixture
def equipo_id():
    equipo = EquipoModel(
        codigo='EQ-001',
        nombre='Compresora',
        area='Mantenimiento',
        fecha_ultimo_mantenimiento=date.today()
    )
    db.session.add(equipo)
    db.session.commit()
    return equipo.id


def crear_mantenimiento(equipo_id, fecha, estado=ESTADO_PENDIENTE):
    return MantenimientoModel(
        equipo_id=equipo_id,
        fecha_programada=fecha,
        descripcion='Mantenimiento preventivo',
        estado=estado
    )


def test_listar_ordenados(repositorio, equipo_id):
    db.session.add_all([
        crear_mantenimiento(
            equipo_id, date.today() + timedelta(days=5)
        ),
        crear_mantenimiento(
            equipo_id, date.today() + timedelta(days=2)
        )
    ])
    db.session.commit()

    resultado = repositorio.listar_ordenados()

    assert len(resultado) == 2
    assert resultado[0].fecha_programada < resultado[1].fecha_programada
    assert all(isinstance(item, Mantenimiento) for item in resultado)


def test_obtener_indicadores(repositorio, equipo_id):
    db.session.add_all([
        crear_mantenimiento(equipo_id, date.today()),
        crear_mantenimiento(
            equipo_id, date.today(), ESTADO_COMPLETADO
        ),
        crear_mantenimiento(
            equipo_id, date.today() - timedelta(days=2)
        )
    ])
    db.session.commit()

    resultado = repositorio.obtener_indicadores()

    assert resultado == {
        'total_mantenimientos': 3,
        'pendientes': 2,
        'completados': 1,
        'vencidos': 1
    }


def test_listar_por_estado_pendiente(repositorio, equipo_id):
    db.session.add_all([
        crear_mantenimiento(
            equipo_id, date.today() + timedelta(days=2)
        ),
        crear_mantenimiento(
            equipo_id, date.today() - timedelta(days=2)
        ),
        crear_mantenimiento(
            equipo_id, date.today(), ESTADO_COMPLETADO
        )
    ])
    db.session.commit()

    resultado = repositorio.listar_por_estado(ESTADO_PENDIENTE)

    assert len(resultado) == 1
    assert resultado[0].fecha_programada > date.today()


def test_listar_por_estado_completado(repositorio, equipo_id):
    db.session.add_all([
        crear_mantenimiento(
            equipo_id, date.today(), ESTADO_COMPLETADO
        ),
        crear_mantenimiento(equipo_id, date.today())
    ])
    db.session.commit()

    resultado = repositorio.listar_por_estado(ESTADO_COMPLETADO)

    assert len(resultado) == 1
    assert resultado[0].estado == ESTADO_COMPLETADO


def test_listar_por_estado_vencido(repositorio, equipo_id):
    db.session.add_all([
        crear_mantenimiento(
            equipo_id, date.today() - timedelta(days=2)
        ),
        crear_mantenimiento(equipo_id, date.today())
    ])
    db.session.commit()

    resultado = repositorio.listar_por_estado('Vencido')

    assert len(resultado) == 1
    assert resultado[0].fecha_programada < date.today()


def test_listar_todos(repositorio, equipo_id):
    db.session.add_all([
        crear_mantenimiento(equipo_id, date.today()),
        crear_mantenimiento(
            equipo_id, date.today(), ESTADO_COMPLETADO
        )
    ])
    db.session.commit()

    resultado = repositorio.listar_por_estado('Todos')

    assert len(resultado) == 2


def test_obtener_por_id(repositorio, equipo_id):
    registro = crear_mantenimiento(equipo_id, date.today())
    db.session.add(registro)
    db.session.commit()

    resultado = repositorio.obtener_por_id(registro.id)

    assert isinstance(resultado, Mantenimiento)
    assert resultado.id == registro.id


def test_obtener_por_id_inexistente(repositorio):
    assert repositorio.obtener_por_id(999) is None


def test_registrar(repositorio, equipo_id):
    mantenimiento = Mantenimiento(
        id=None,
        equipo_id=equipo_id,
        fecha_programada=date.today() + timedelta(days=3),
        descripcion='Inspección general',
        estado=ESTADO_PENDIENTE
    )

    resultado = repositorio.registrar(mantenimiento)

    assert isinstance(resultado, Mantenimiento)
    assert resultado.id is not None
    assert resultado.descripcion == 'Inspección general'


def test_actualizar(repositorio, equipo_id):
    registro = crear_mantenimiento(equipo_id, date.today())
    db.session.add(registro)
    db.session.commit()

    mantenimiento = Mantenimiento(
        id=registro.id,
        equipo_id=equipo_id,
        fecha_programada=registro.fecha_programada,
        descripcion=registro.descripcion,
        estado=ESTADO_COMPLETADO
    )

    resultado = repositorio.actualizar(mantenimiento)

    assert resultado.estado == ESTADO_COMPLETADO

    registro_bd = db.session.get(MantenimientoModel, registro.id)
    assert registro_bd.estado == ESTADO_COMPLETADO


def test_actualizar_inexistente(repositorio, equipo_id):
    mantenimiento = Mantenimiento(
        id=999,
        equipo_id=equipo_id,
        fecha_programada=date.today(),
        descripcion='Inspección',
        estado=ESTADO_COMPLETADO
    )

    with pytest.raises(
        ValueError,
        match='El mantenimiento solicitado no existe.'
    ):
        repositorio.actualizar(mantenimiento)
