
from abc import ABC, abstractmethod

from app.domain.mantenimiento import Mantenimiento


class MantenimientoRepositoryBase(ABC):
    """Define las operaciones comunes para gestionar mantenimientos."""

    @abstractmethod
    def listar_ordenados(self):  # pragma: no cover
        pass

    @abstractmethod
    def obtener_indicadores(self):  # pragma: no cover
        pass

    @abstractmethod
    def listar_por_estado(self, filtro_estado='Todos'):  # pragma: no cover
        pass

    @abstractmethod
    def obtener_por_id(self, mantenimiento_id: int) -> Mantenimiento | None:  # pragma: no cover
        pass

    @abstractmethod
    def registrar(self, mantenimiento: Mantenimiento) -> Mantenimiento:  # pragma: no cover
        pass

    @abstractmethod
    def actualizar(self, mantenimiento: Mantenimiento) -> Mantenimiento:  # pragma: no cover
        pass
