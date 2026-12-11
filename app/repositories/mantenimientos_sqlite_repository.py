
from datetime import date

from app.models import (
    db,
    Equipo as EquipoModel,
    Mantenimiento as MantenimientoModel,
    ESTADO_PENDIENTE,
    ESTADO_COMPLETADO
)
from app.domain.mantenimiento import Mantenimiento
from app.repositories.mantenimientos_repository_base import (
    MantenimientoRepositoryBase
)

from app.domain.equipo import Equipo as EquipoDomain

class MantenimientoSQLiteRepository(MantenimientoRepositoryBase):
    """Implementa la persistencia de mantenimientos con SQLite."""

    @staticmethod
    def _convertir_a_dominio(mantenimiento_model):
        equipo_model = mantenimiento_model.equipo

        equipo = EquipoDomain(
            id=equipo_model.id,
            codigo=equipo_model.codigo,
            nombre=equipo_model.nombre,
            area=equipo_model.area,
            fecha_ultimo_mantenimiento=(
                equipo_model.fecha_ultimo_mantenimiento
            )
        )

        return Mantenimiento(
            id=mantenimiento_model.id,
            equipo_id=mantenimiento_model.equipo_id,
            fecha_programada=mantenimiento_model.fecha_programada,
            descripcion=mantenimiento_model.descripcion,
            estado=mantenimiento_model.estado,
            equipo=equipo
        )

    def listar_ordenados(self):
        registros = MantenimientoModel.query.order_by(
            MantenimientoModel.fecha_programada
        ).all()

        return [
            self._convertir_a_dominio(registro)
            for registro in registros
        ]

    def obtener_indicadores(self):
        return {
            'total_mantenimientos': MantenimientoModel.query.count(),
            'pendientes': MantenimientoModel.query.filter_by(
                estado=ESTADO_PENDIENTE
            ).count(),
            'completados': MantenimientoModel.query.filter_by(
                estado=ESTADO_COMPLETADO
            ).count(),
            'vencidos': MantenimientoModel.query.filter(
                MantenimientoModel.estado == ESTADO_PENDIENTE,
                MantenimientoModel.fecha_programada < date.today()
            ).count()
        }

    def listar_por_estado(self, filtro_estado='Todos'):
        consulta = MantenimientoModel.query

        if filtro_estado == ESTADO_PENDIENTE:
            consulta = consulta.filter(
                MantenimientoModel.estado == ESTADO_PENDIENTE,
                MantenimientoModel.fecha_programada >= date.today()
            )
        elif filtro_estado == ESTADO_COMPLETADO:
            consulta = consulta.filter(
                MantenimientoModel.estado == ESTADO_COMPLETADO
            )
        elif filtro_estado == 'Vencido':
            consulta = consulta.filter(
                MantenimientoModel.estado == ESTADO_PENDIENTE,
                MantenimientoModel.fecha_programada < date.today()
            )

        registros = consulta.join(EquipoModel).order_by(
            MantenimientoModel.fecha_programada
        ).all()

        return [
            self._convertir_a_dominio(registro)
            for registro in registros
        ]

    def obtener_por_id(self, mantenimiento_id: int) -> Mantenimiento | None:
        registro = db.session.get(MantenimientoModel, mantenimiento_id)

        if registro is None:
            return None

        return self._convertir_a_dominio(registro)

    def registrar(self, mantenimiento: Mantenimiento) -> Mantenimiento:
        registro = MantenimientoModel(
            equipo_id=mantenimiento.equipo_id,
            fecha_programada=mantenimiento.fecha_programada,
            descripcion=mantenimiento.descripcion,
            estado=mantenimiento.estado
        )

        db.session.add(registro)
        db.session.commit()

        return self._convertir_a_dominio(registro)

    def actualizar(self, mantenimiento: Mantenimiento) -> Mantenimiento:
        registro = db.session.get(MantenimientoModel, mantenimiento.id)

        if registro is None:
            raise ValueError('El mantenimiento solicitado no existe.')

        registro.estado = mantenimiento.estado
        db.session.commit()

        return self._convertir_a_dominio(registro)
