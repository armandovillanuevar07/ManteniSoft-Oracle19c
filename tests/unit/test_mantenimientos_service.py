
from datetime import date
from unittest.mock import MagicMock, patch

import pytest

from app.models import ESTADO_PENDIENTE, ESTADO_COMPLETADO
from app.services.mantenimientos_service import (
    MantenimientoService,
    DatosMantenimiento,
)


@pytest.fixture
def repositorios():
    mantenimiento_repository = MagicMock()
    equipo_repository = MagicMock()

    servicio = MantenimientoService(
        mantenimiento_repository=mantenimiento_repository,
        equipo_repository=equipo_repository,
    )

    return servicio, mantenimiento_repository, equipo_repository


def test_programar_mantenimiento_correctamente(repositorios):
    servicio, mantenimiento_repo, equipo_repo = repositorios

    equipo_repo.obtener_por_id.return_value = MagicMock(id=1)
    mantenimiento_repo.registrar.side_effect = lambda mantenimiento: mantenimiento

    datos = {
        'equipo_id': '1',
        'fecha_programada': '2026-12-20',
        'descripcion': 'Inspección preventiva',
    }

    mantenimiento = servicio.programar(datos)

    assert mantenimiento.id is None
    assert mantenimiento.equipo_id == 1
    assert mantenimiento.fecha_programada == date(2026, 12, 20)
    assert mantenimiento.descripcion == 'Inspección preventiva'
    assert mantenimiento.estado == ESTADO_PENDIENTE

    equipo_repo.obtener_por_id.assert_called_once_with(1)
    mantenimiento_repo.registrar.assert_called_once()


def test_programar_mantenimiento_con_campos_vacios(repositorios):
    servicio, _, _ = repositorios

    datos = {
        'equipo_id': '',
        'fecha_programada': '',
        'descripcion': '',
    }

    with pytest.raises(ValueError, match='Todos los campos son obligatorios.'):
        servicio.programar(datos)


def test_programar_mantenimiento_con_equipo_inexistente(repositorios):
    servicio, mantenimiento_repo, equipo_repo = repositorios

    equipo_repo.obtener_por_id.return_value = None

    datos = {
        'equipo_id': '999',
        'fecha_programada': '2026-12-20',
        'descripcion': 'Inspección preventiva',
    }

    with pytest.raises(ValueError, match='El equipo seleccionado no existe.'):
        servicio.programar(datos)

    equipo_repo.obtener_por_id.assert_called_once_with(999)
    mantenimiento_repo.registrar.assert_not_called()


def test_programar_mantenimiento_con_fecha_invalida(repositorios):
    servicio, mantenimiento_repo, equipo_repo = repositorios

    equipo_repo.obtener_por_id.return_value = MagicMock(id=1)

    datos = {
        'equipo_id': '1',
        'fecha_programada': 'fecha-invalida',
        'descripcion': 'Inspección preventiva',
    }

    with pytest.raises(ValueError, match='La fecha ingresada no es válida.'):
        servicio.programar(datos)

    mantenimiento_repo.registrar.assert_not_called()


def test_completar_mantenimiento_correctamente(repositorios):
    servicio, mantenimiento_repo, _ = repositorios

    mantenimiento = MagicMock()
    mantenimiento.estado = ESTADO_PENDIENTE
    mantenimiento_repo.obtener_por_id.return_value = mantenimiento
    mantenimiento_repo.actualizar.return_value = mantenimiento

    resultado = servicio.completar(1)

    assert resultado.estado == ESTADO_COMPLETADO
    mantenimiento_repo.obtener_por_id.assert_called_once_with(1)
    mantenimiento_repo.actualizar.assert_called_once_with(mantenimiento)


def test_completar_mantenimiento_inexistente(repositorios):
    servicio, mantenimiento_repo, _ = repositorios

    mantenimiento_repo.obtener_por_id.return_value = None

    with pytest.raises(
        ValueError,
        match='El mantenimiento solicitado no existe.'
    ):
        servicio.completar(999)

    mantenimiento_repo.actualizar.assert_not_called()


def test_listar_mantenimientos(repositorios):
    servicio, mantenimiento_repo, _ = repositorios

    mantenimientos = [MagicMock()]
    mantenimiento_repo.listar_ordenados.return_value = mantenimientos

    resultado = servicio.listar()

    assert resultado == mantenimientos
    mantenimiento_repo.listar_ordenados.assert_called_once()


def test_listar_seguimiento_todos(repositorios):
    servicio, mantenimiento_repo, _ = repositorios

    mantenimientos = [MagicMock()]
    mantenimiento_repo.listar_por_estado.return_value = mantenimientos

    resultado = servicio.listar_seguimiento('Todos')

    assert resultado == mantenimientos
    mantenimiento_repo.listar_por_estado.assert_called_once_with('Todos')


def test_listar_seguimiento_pendientes(repositorios):
    servicio, mantenimiento_repo, _ = repositorios

    mantenimiento_repo.listar_por_estado.return_value = []

    resultado = servicio.listar_seguimiento(ESTADO_PENDIENTE)

    assert resultado == []
    mantenimiento_repo.listar_por_estado.assert_called_once_with(
        ESTADO_PENDIENTE
    )


def test_listar_seguimiento_completados(repositorios):
    servicio, mantenimiento_repo, _ = repositorios

    mantenimiento_repo.listar_por_estado.return_value = []

    resultado = servicio.listar_seguimiento(ESTADO_COMPLETADO)

    assert resultado == []
    mantenimiento_repo.listar_por_estado.assert_called_once_with(
        ESTADO_COMPLETADO
    )


def test_listar_seguimiento_vencidos(repositorios):
    servicio, mantenimiento_repo, _ = repositorios

    mantenimiento_repo.listar_por_estado.return_value = []

    resultado = servicio.listar_seguimiento('Vencido')

    assert resultado == []
    mantenimiento_repo.listar_por_estado.assert_called_once_with('Vencido')


def test_obtener_indicadores(repositorios):
    servicio, mantenimiento_repo, _ = repositorios

    indicadores = {
        'total_mantenimientos': 10,
        'pendientes': 4,
        'completados': 5,
        'vencidos': 1,
    }
    mantenimiento_repo.obtener_indicadores.return_value = indicadores

    resultado = servicio.obtener_indicadores()

    assert resultado == indicadores
    mantenimiento_repo.obtener_indicadores.assert_called_once()


def test_datos_mantenimiento_agrupa_parametros():
    datos = DatosMantenimiento(
        equipo_id=1,
        fecha_programada='2026-12-20',
        descripcion='Inspección preventiva',
    )

    assert datos.equipo_id == 1
    assert datos.fecha_programada == '2026-12-20'
    assert datos.descripcion == 'Inspección preventiva'


def test_datos_mantenimiento_es_inmutable():
    datos = DatosMantenimiento(
        equipo_id=1,
        fecha_programada='2026-12-20',
        descripcion='Inspección preventiva',
    )

    with pytest.raises(AttributeError):
        datos.equipo_id = 2


@patch('app.services.mantenimientos_service.crear_repositorios')
def test_inicializar_servicio_con_repositorios_predeterminados(
    mock_crear_repositorios
):
    mantenimiento_repository = MagicMock()
    equipo_repository = MagicMock()

    mock_crear_repositorios.return_value = {
        'mantenimiento': mantenimiento_repository,
        'equipo': equipo_repository
    }

    servicio = MantenimientoService()

    assert servicio.mantenimiento_repository is mantenimiento_repository
    assert servicio.equipo_repository is equipo_repository
    mock_crear_repositorios.assert_called_once_with()
