from datetime import date
from unittest.mock import MagicMock, patch

import pytest

from app.domain.equipo import Equipo
from app.services.equipos_service import EquipoService


@pytest.fixture
def repository():
    return MagicMock()


@pytest.fixture
def service(repository):
    return EquipoService(repository)


def test_registrar_equipo_correctamente(service, repository):
    datos = {
        'codigo': 'eq-001',
        'nombre': 'Compresora',
        'area': 'Mantenimiento',
        'fecha_ultimo_mantenimiento': '2026-12-01',
    }

    repository.registrar.side_effect = lambda equipo: equipo

    equipo = service.registrar(datos)

    assert isinstance(equipo, Equipo)
    assert equipo.codigo == 'EQ-001'
    assert equipo.nombre == 'Compresora'
    assert equipo.area == 'Mantenimiento'
    assert equipo.fecha_ultimo_mantenimiento == date(2026, 12, 1)
    repository.registrar.assert_called_once()


def test_registrar_equipo_con_campos_vacios(service):
    datos = {
        'codigo': '',
        'nombre': 'Compresora',
        'area': 'Mantenimiento',
        'fecha_ultimo_mantenimiento': '2026-12-01',
    }

    with pytest.raises(ValueError, match='Todos los campos son obligatorios.'):
        service.registrar(datos)


def test_registrar_equipo_con_fecha_invalida(service):
    datos = {
        'codigo': 'EQ-002',
        'nombre': 'Compresora',
        'area': 'Mantenimiento',
        'fecha_ultimo_mantenimiento': 'fecha-invalida',
    }

    with pytest.raises(ValueError, match='La fecha ingresada no es válida.'):
        service.registrar(datos)


def test_listar_equipos(service, repository):
    equipos = [
        Equipo(
            id=1,
            codigo='EQ-003',
            nombre='Bomba',
            area='Producción',
            fecha_ultimo_mantenimiento=date(2026, 12, 1),
        )
    ]

    repository.listar_ordenados.return_value = equipos

    resultado = service.listar()

    assert resultado == equipos
    repository.listar_ordenados.assert_called_once()


def test_contar_equipos(service, repository):
    repository.contar.return_value = 5

    resultado = service.contar()

    assert resultado == 5
    repository.contar.assert_called_once()

@patch('app.services.equipos_service.crear_repositorios')
def test_inicializar_servicio_con_repositorio_predeterminado(
    mock_crear_repositorios
):
    repository = MagicMock()
    mock_crear_repositorios.return_value = {
        'equipo': repository,
        'mantenimiento': MagicMock()
    }

    service = EquipoService()

    assert service.repository is repository
    mock_crear_repositorios.assert_called_once_with()