
from datetime import datetime

from app.domain.mantenimiento import Mantenimiento
from app.models import ESTADO_PENDIENTE, ESTADO_COMPLETADO
from app.repositories.repository_factory import crear_repositorios
from app.services.datos_mantenimiento import DatosMantenimiento


class MantenimientoService:
    """Gestiona las reglas de negocio de los mantenimientos."""

    def __init__(self, mantenimiento_repository=None, equipo_repository=None):
        repositorios = None

        if mantenimiento_repository is None or equipo_repository is None:
            repositorios = crear_repositorios()

        self.mantenimiento_repository = (
            mantenimiento_repository
            if mantenimiento_repository is not None
            else repositorios["mantenimiento"]
        )

        self.equipo_repository = (
            equipo_repository
            if equipo_repository is not None
            else repositorios["equipo"]
        )

    def programar(self, datos):
        """Valida y programa un mantenimiento."""

        equipo_id = datos.get('equipo_id')

        try:
            equipo_id = int(equipo_id) if equipo_id else None
        except (TypeError, ValueError):
            equipo_id = None

        fecha = datos.get('fecha_programada', '')
        descripcion = datos.get('descripcion', '').strip()

        if not equipo_id or not fecha or not descripcion:
            raise ValueError('Todos los campos son obligatorios.')

        parametros = DatosMantenimiento(
            equipo_id=equipo_id,
            fecha_programada=fecha,
            descripcion=descripcion,
        )

        equipo = self.equipo_repository.obtener_por_id(
            parametros.equipo_id
        )

        if equipo is None:
            raise ValueError('El equipo seleccionado no existe.')

        try:
            fecha_convertida = datetime.strptime(
                parametros.fecha_programada, '%Y-%m-%d'
            ).date()
        except ValueError:
            raise ValueError('La fecha ingresada no es válida.')

        mantenimiento = Mantenimiento(
            id=None,
            equipo_id=parametros.equipo_id,
            fecha_programada=fecha_convertida,
            descripcion=parametros.descripcion,
            estado=ESTADO_PENDIENTE
        )

        return self.mantenimiento_repository.registrar(mantenimiento)

    def completar(self, mantenimiento_id):
        """Marca un mantenimiento como completado."""

        mantenimiento = self.mantenimiento_repository.obtener_por_id(
            mantenimiento_id
        )

        if mantenimiento is None:
            raise ValueError('El mantenimiento solicitado no existe.')

        mantenimiento.estado = ESTADO_COMPLETADO

        return self.mantenimiento_repository.actualizar(mantenimiento)

    def listar(self):
        """Lista los mantenimientos ordenados por fecha."""
        return self.mantenimiento_repository.listar_ordenados()

    def listar_seguimiento(self, filtro_estado='Todos'):
        """Obtiene el seguimiento aplicando filtros en la base de datos."""
        return self.mantenimiento_repository.listar_por_estado(filtro_estado)

    def obtener_indicadores(self):
        """Obtiene los indicadores de mantenimientos para el panel."""
        return self.mantenimiento_repository.obtener_indicadores()
