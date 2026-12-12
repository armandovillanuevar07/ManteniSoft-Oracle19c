import pytest

from app import create_app
from app.models import db, Equipo


@pytest.fixture
def app_context():
    app = create_app({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
    })

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


def test_registrar_equipo_correctamente(app_context):
    datos = {
        'codigo': 'eq-001',
        'nombre': 'Compresora',
        'area': 'Mantenimiento',
        'fecha_ultimo_mantenimiento': '2026-12-01',
    }

    equipo = app_context.extensions['equipo_service'].registrar(datos)

    assert equipo.codigo == 'EQ-001'
    assert equipo.nombre == 'Compresora'
    assert equipo.area == 'Mantenimiento'
    assert equipo.fecha_ultimo_mantenimiento.isoformat() == '2026-12-01'


def test_registrar_equipo_con_campos_vacios(app_context):
    datos = {
        'codigo': '',
        'nombre': 'Compresora',
        'area': 'Mantenimiento',
        'fecha_ultimo_mantenimiento': '2026-12-01',
    }

    with pytest.raises(ValueError, match='Todos los campos son obligatorios.'):
        app_context.extensions['equipo_service'].registrar(datos)


def test_registrar_equipo_con_fecha_invalida(app_context):
    datos = {
        'codigo': 'EQ-002',
        'nombre': 'Compresora',
        'area': 'Mantenimiento',
        'fecha_ultimo_mantenimiento': 'fecha-invalida',
    }

    with pytest.raises(ValueError, match='La fecha ingresada no es válida.'):
        app_context.extensions['equipo_service'].registrar(datos)


def test_listar_equipos(app_context):
    equipo = Equipo(
        codigo='EQ-003',
        nombre='Bomba',
        area='Producción',
        fecha_ultimo_mantenimiento=db.func.current_date(),
    )
    db.session.add(equipo)
    db.session.commit()

    resultado = app_context.extensions['equipo_service'].listar()

    assert len(resultado) == 1
    assert resultado[0].codigo == 'EQ-003'