
from dataclasses import dataclass
from datetime import date

from app.domain.equipo import Equipo


@dataclass
class Mantenimiento:
    """Representa un mantenimiento dentro del dominio de ManteniSoft."""

    id: int | None
    equipo_id: int
    fecha_programada: date
    descripcion: str
    estado: str
    equipo: Equipo | None = None
