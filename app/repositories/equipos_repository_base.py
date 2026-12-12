
from abc import ABC, abstractmethod

from app.domain.equipo import Equipo


class EquipoRepositoryBase(ABC):
    """Define las operaciones comunes para gestionar equipos."""

    @abstractmethod
    def listar_ordenados(self):  # pragma: no cover
        pass

    @abstractmethod
    def contar(self):  # pragma: no cover
        pass

    @abstractmethod
    def obtener_por_id(self, equipo_id: int) -> Equipo | None:  # pragma: no cover
        pass

    @abstractmethod
    def registrar(self, equipo: Equipo) -> Equipo:  # pragma: no cover
        pass
