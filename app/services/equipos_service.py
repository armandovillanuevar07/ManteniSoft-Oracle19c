
from datetime import datetime

from app.domain.equipo import Equipo
from app.repositories.repository_factory import crear_repositorios


class EquipoService:
    def __init__(self, repository=None):
        if repository is None:
            repository = crear_repositorios()["equipo"]

        self.repository = repository

    def registrar(self, datos):
        codigo = datos.get('codigo', '').strip().upper()
        nombre = datos.get('nombre', '').strip()
        area = datos.get('area', '').strip()
        fecha = datos.get('fecha_ultimo_mantenimiento', '')

        if not all([codigo, nombre, area, fecha]):
            raise ValueError('Todos los campos son obligatorios.')

        try:
            fecha_convertida = datetime.strptime(
                fecha, '%Y-%m-%d'
            ).date()
        except ValueError:
            raise ValueError('La fecha ingresada no es válida.')

        equipo = Equipo(
            id=None,
            codigo=codigo,
            nombre=nombre,
            area=area,
            fecha_ultimo_mantenimiento=fecha_convertida
        )

        return self.repository.registrar(equipo)

    def listar(self):
        return self.repository.listar_ordenados()

    def contar(self):
        return self.repository.contar()
