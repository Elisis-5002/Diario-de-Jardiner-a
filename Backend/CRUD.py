from sqlalchemy.orm import Session
import Modelos
import Schemas

def crear_planta(
        db: Session, #conexion con SQLite
        planta: Schemas.PlantaCreate #tipo de objeto
):
    #Construcción del objeto
    nueva_planta = Modelos.Planta(
        planta_nombre=planta.planta_nombre,
        usr_id=planta.usr_id,
        id_especie=planta.id_especie
    )

#Guardarlo en la database
    db.add(nueva_planta)
    db.commit()
    db.refresh(nueva_planta)

    return nueva_planta

def obtener_plantas(db: Session):
    return db.query(Modelos.Planta).all()

def obtener_planta(
        db: Session,
        planta_id: int
):
    return (
        db.query(Modelos.Planta)
        .filter(Modelos.Planta.planta_id == planta_id)
        .first()
    )

def actualizar_planta(
        db: Session,
        planta_id: int,
        nuevo_nombre: str
):
    planta = obtener_planta(db, planta_id)

    if planta:
        planta.planta_nombre = nuevo_nombre
        db.commit()
        db.refresh(planta)

    return planta

def eliminar_planta(
        db: Session,
        planta_id: int
):
    planta = obtener_planta(db, planta_id)

    if planta:
        db.delete(planta)
        db.commit()

    return planta