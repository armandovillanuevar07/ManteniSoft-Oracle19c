
from app.models import db, Equipo as EquipoModel
from app.domain.equipo import Equipo
from app.repositories.equipos_repository_base import EquipoRepositoryBase


class EquipoSQLiteRepository(EquipoRepositoryBase):
    """Implementa la persistencia de equipos mediante SQLite y SQLAlchemy."""

    @staticmethod
    def _convertir_a_dominio(equipo_model):
        return Equipo(
            id=equipo_model.id,
            codigo=equipo_model.codigo,
            nombre=equipo_model.nombre,
            area=equipo_model.area,
            fecha_ultimo_mantenimiento=equipo_model.fecha_ultimo_mantenimiento
        )

    def listar_ordenados(self):
        equipos = EquipoModel.query.order_by(EquipoModel.codigo).all()
        return [self._convertir_a_dominio(equipo) for equipo in equipos]

    def contar(self):
        return EquipoModel.query.count()

    def obtener_por_id(self, equipo_id: int) -> Equipo | None:
        equipo = db.session.get(EquipoModel, equipo_id)

        if equipo is None:
            return None

        return self._convertir_a_dominio(equipo)

    def registrar(self, equipo: Equipo) -> Equipo:
        equipo_model = EquipoModel(
            codigo=equipo.codigo,
            nombre=equipo.nombre,
            area=equipo.area,
            fecha_ultimo_mantenimiento=equipo.fecha_ultimo_mantenimiento
        )

        db.session.add(equipo_model)
        db.session.commit()

        return self._convertir_a_dominio(equipo_model)
