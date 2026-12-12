
from dataclasses import dataclass
from datetime import date


@dataclass
class Equipo:
    """Representa un equipo dentro del dominio de ManteniSoft."""

    id: int | None
    codigo: str
    nombre: str
    area: str
    fecha_ultimo_mantenimiento: date
