from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy import Date
from sqlalchemy import DateTime
from datetime import date
from sqlalchemy.orm import relationship

from Backend.database import Base


class Usuario(Base):
    __tablename__ = "usuarios"

#en SQLite cuando una columna es integer y primary key es autoincremental por default
    usr_id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable =False)
    #Agregamos index en correo en caso de querer buscas por el usuario por este campo
    correo = Column(String, unique=True, nullable = False, index = True)
    fecha_registro = Column(Date, default=date.today)
    password_hash = Column(String, nullable = False)

    #declarar plantas como un atributo que sea una coleccion de objetos Planta
    plantas = relationship(
        "Planta",
        back_populates="usuario",
        cascade="all, delete-orphan"
    )

class Especie(Base):
    __tablename__ = "especie"

    id_especie = Column(Integer, primary_key=True, index=True)
    nombre_cientifico = Column(String(255), unique=True, nullable=False, index=True)
    nombre_comun = Column(String(255))
    imagen = Column(String(500))
    origen = Column(String(255))
    simbolismo = Column(String(255))
    usos = Column(String(255))
    nivel_riego = Column(String(255))
    nivel_luz = Column(String(255))
    toxicidad = Column(String(255))
    api_ref_id = Column(Integer, unique=True, index=True)
    fecha_cache = Column(DateTime)

    plantas = relationship(
        "Planta",
        back_populates="especie"
    )

class Planta(Base):

    __tablename__ = "planta"

    planta_id = Column(Integer, primary_key=True)
    planta_nombre = Column(String(255), nullable=False)
    planta_fecha = Column(Date, default = date.today)

    usr_id = Column(
        Integer,
        ForeignKey("usuarios.usr_id"),
        nullable=False,
        index=True,
        default=1
    )

    id_especie = Column(
        Integer,
        ForeignKey("especie.id_especie"),
        nullable=False
    )

#Relaciones con otras tablas
    usuario = relationship(
        "Usuario",
        back_populates="plantas"
    )

    especie = relationship(
        "Especie",
        back_populates="plantas"
    )

#A partir de aqui tienen cascade pq sin planta estas tablas no existen
    riegos = relationship(
        "Riego",
        back_populates="planta",
        cascade="all, delete-orphan"
    )

    fotos = relationship(
        "Foto",
        back_populates="planta",
        cascade="all, delete-orphan"
    )

    notas = relationship(
        "Nota",
        back_populates="planta",
        cascade="all, delete-orphan"
    )

    fertilizaciones = relationship(
        "Fertilizacion",
        back_populates="planta",
        cascade="all, delete-orphan"
    )

class Riego(Base):
    __tablename__ = "riego"

    riego_id = Column(Integer, primary_key=True)
    fecha_riego = Column(Date, default = date.today)
    cant_agua = Column(Integer)
    observaciones = Column(String(255))

    planta_id = Column(
        Integer,
        ForeignKey("planta.planta_id"),
        nullable=False
    )

    planta = relationship(
        "Planta",
        back_populates="riegos"
    )

class Foto(Base):
    __tablename__ = "fotos"

    id_foto = Column(Integer, primary_key=True)
    url_imagen = Column(String(255))
    fecha_foto = Column(Date, default = date.today)
    comentario = Column(String(255))

    planta_id = Column(
        Integer,
        ForeignKey("planta.planta_id"),
        nullable=False
    )

    planta = relationship(
        "Planta",
        back_populates="fotos"
    )

class Nota(Base):
    __tablename__ = "notas"

    id_nota = Column(Integer, primary_key=True)
    fecha_nota = Column(Date, default = date.today)
    texto = Column(String(255))

    planta_id = Column(
        Integer,
        ForeignKey("planta.planta_id"),
        nullable=False
    )

    planta = relationship(
        "Planta",
        back_populates="notas"
    )

class Fertilizacion(Base):
    __tablename__ = "fertilizaciones"

    id_fert = Column(Integer, primary_key=True)
    fecha_fert = Column(Date, default = date.today)
    tipo_fert = Column(String(255))
    observaciones = Column(String(255))

    planta_id = Column(
        Integer,
        ForeignKey("planta.planta_id"),
        nullable=False
    )

    planta = relationship(
        "Planta",
        back_populates="fertilizaciones"
    )

