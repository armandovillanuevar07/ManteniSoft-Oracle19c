from dataclasses import dataclass


@dataclass(frozen=True)
class DatosMantenimiento:
    """Agrupa los datos necesarios para programar un mantenimiento."""

    equipo_id: int
    fecha_programada: str
    descripcion: str