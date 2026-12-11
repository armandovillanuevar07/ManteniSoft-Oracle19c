
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
ESTADO_PENDIENTE = "Pendiente"
ESTADO_COMPLETADO = "Completado"


class Equipo(db.Model):
    __tablename__ = "equipos"

    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False)
    nombre = db.Column(db.String(100), nullable=False)
    area = db.Column(db.String(100), nullable=False)
    fecha_ultimo_mantenimiento = db.Column(db.Date, nullable=False)

    _mantenimientos = db.relationship(
        "Mantenimiento",
        backref="equipo",
        lazy=True,
        cascade="all, delete-orphan"
    )

    @property
    def mantenimientos(self):
        """Expone los mantenimientos sin permitir modificar la colección."""
        return tuple(self._mantenimientos)

    def agregar_mantenimiento(self, mantenimiento):
        """Agrega un mantenimiento a la colección interna."""
        self._mantenimientos.append(mantenimiento)

    def __repr__(self):
        return f"<Equipo {self.codigo}: {self.nombre}>"


class Mantenimiento(db.Model):
    __tablename__ = "mantenimientos"

    id = db.Column(db.Integer, primary_key=True)
    equipo_id = db.Column(
        db.Integer,
        db.ForeignKey("equipos.id"),
        nullable=False
    )
    fecha_programada = db.Column(db.Date, nullable=False)
    descripcion = db.Column(db.String(250), nullable=False)
    estado = db.Column(
        db.String(20),
        nullable=False,
        default=ESTADO_PENDIENTE
    )

    def __repr__(self):
        return f"<Mantenimiento {self.id}: {self.estado}>"
