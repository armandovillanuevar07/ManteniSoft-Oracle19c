
import pytest
from datetime import date, timedelta

from app import create_app
from app.models import (
    db,
    Equipo,
    Mantenimiento,
    ESTADO_PENDIENTE,
    ESTADO_COMPLETADO,
)


@pytest.fixture
def app_context():
    app = create_app({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
    })

    with app.app_context():
        db.create_all()

        equipo = Equipo(
            codigo='EQ-001',
            nombre='Compresora',
            area='Mantenimiento',
            fecha_ultimo_mantenimiento=date(2026, 12, 1),
        )
        db.session.add(equipo)
        db.session.commit()

        yield app

        db.session.remove()
        db.drop_all()
        db.engine.dispose()


@pytest.fixture
def mantenimiento_service(app_context):
    return app_context.extensions['mantenimiento_service']


def test_programar_mantenimiento_correctamente(
    app_context, mantenimiento_service
):
    equipo = Equipo.query.filter_by(codigo='EQ-001').first()

    datos = {
        'equipo_id': str(equipo.id),
        'fecha_programada': '2026-12-20',
        'descripcion': 'Inspección preventiva',
    }

    mantenimiento = mantenimiento_service.programar(datos)

    assert mantenimiento.equipo_id == equipo.id
    assert mantenimiento.fecha_programada == date(2026, 12, 20)
    assert mantenimiento.descripcion == 'Inspección preventiva'
    assert mantenimiento.estado == ESTADO_PENDIENTE


def test_programar_mantenimiento_con_campos_vacios(
    mantenimiento_service
):
    datos = {
        'equipo_id': '',
        'fecha_programada': '',
        'descripcion': '',
    }

    with pytest.raises(
        ValueError,
        match='Todos los campos son obligatorios.'
    ):
        mantenimiento_service.programar(datos)


def test_programar_mantenimiento_con_equipo_inexistente(
    mantenimiento_service
):
    datos = {
        'equipo_id': '999',
        'fecha_programada': '2026-12-20',
        'descripcion': 'Inspección preventiva',
    }

    with pytest.raises(
        ValueError,
        match='El equipo seleccionado no existe.'
    ):
        mantenimiento_service.programar(datos)


def test_programar_mantenimiento_con_fecha_invalida(
    app_context, mantenimiento_service
):
    equipo = Equipo.query.filter_by(codigo='EQ-001').first()

    datos = {
        'equipo_id': str(equipo.id),
        'fecha_programada': 'fecha-invalida',
        'descripcion': 'Inspección preventiva',
    }

    with pytest.raises(
        ValueError,
        match='La fecha ingresada no es válida.'
    ):
        mantenimiento_service.programar(datos)


def test_completar_mantenimiento_correctamente(
    app_context, mantenimiento_service
):
    equipo = Equipo.query.filter_by(codigo='EQ-001').first()

    mantenimiento = Mantenimiento(
        equipo_id=equipo.id,
        fecha_programada=date(2026, 12, 20),
        descripcion='Inspección preventiva',
        estado=ESTADO_PENDIENTE,
    )
    db.session.add(mantenimiento)
    db.session.commit()

    resultado = mantenimiento_service.completar(mantenimiento.id)

    assert resultado.estado == ESTADO_COMPLETADO


def test_completar_mantenimiento_inexistente(
    mantenimiento_service
):
    with pytest.raises(
        ValueError,
        match='El mantenimiento solicitado no existe.'
    ):
        mantenimiento_service.completar(999)


def test_listar_mantenimientos(
    app_context, mantenimiento_service
):
    equipo = Equipo.query.filter_by(codigo='EQ-001').first()

    mantenimiento = Mantenimiento(
        equipo_id=equipo.id,
        fecha_programada=date(2026, 12, 20),
        descripcion='Inspección preventiva',
        estado=ESTADO_PENDIENTE,
    )
    db.session.add(mantenimiento)
    db.session.commit()

    resultado = mantenimiento_service.listar()

    assert len(resultado) == 1
    assert resultado[0].descripcion == 'Inspección preventiva'


def test_listar_seguimiento_todos(
    app_context, mantenimiento_service
):
    equipo = Equipo.query.filter_by(codigo='EQ-001').first()

    mantenimiento = Mantenimiento(
        equipo_id=equipo.id,
        fecha_programada=date.today() + timedelta(days=5),
        descripcion='Inspección preventiva',
        estado=ESTADO_PENDIENTE,
    )
    db.session.add(mantenimiento)
    db.session.commit()

    resultado = mantenimiento_service.listar_seguimiento('Todos')

    assert len(resultado) == 1


def test_listar_seguimiento_pendientes(
    app_context, mantenimiento_service
):
    equipo = Equipo.query.filter_by(codigo='EQ-001').first()

    mantenimiento = Mantenimiento(
        equipo_id=equipo.id,
        fecha_programada=date.today() + timedelta(days=5),
        descripcion='Inspección preventiva',
        estado=ESTADO_PENDIENTE,
    )
    db.session.add(mantenimiento)
    db.session.commit()

    resultado = mantenimiento_service.listar_seguimiento(
        ESTADO_PENDIENTE
    )

    assert len(resultado) == 1
    assert resultado[0].estado == ESTADO_PENDIENTE


def test_listar_seguimiento_completados(
    app_context, mantenimiento_service
):
    equipo = Equipo.query.filter_by(codigo='EQ-001').first()

    mantenimiento = Mantenimiento(
        equipo_id=equipo.id,
        fecha_programada=date.today(),
        descripcion='Inspección preventiva',
        estado=ESTADO_COMPLETADO,
    )
    db.session.add(mantenimiento)
    db.session.commit()

    resultado = mantenimiento_service.listar_seguimiento(
        ESTADO_COMPLETADO
    )

    assert len(resultado) == 1
    assert resultado[0].estado == ESTADO_COMPLETADO


def test_listar_seguimiento_vencidos(
    app_context, mantenimiento_service
):
    equipo = Equipo.query.filter_by(codigo='EQ-001').first()

    mantenimiento = Mantenimiento(
        equipo_id=equipo.id,
        fecha_programada=date.today() - timedelta(days=5),
        descripcion='Inspección preventiva',
        estado=ESTADO_PENDIENTE,
    )
    db.session.add(mantenimiento)
    db.session.commit()

    resultado = mantenimiento_service.listar_seguimiento('Vencido')

    assert len(resultado) == 1
    assert resultado[0].fecha_programada < date.today()


def test_listar_seguimiento_filtro_no_reconocido(
    mantenimiento_service
):
    resultado = mantenimiento_service.listar_seguimiento(
        'FiltroIncorrecto'
    )

    assert resultado == []
