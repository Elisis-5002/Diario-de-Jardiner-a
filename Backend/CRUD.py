from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
from Backend.ServiciosAPI.perenual_service import obtener_detalles
from Backend import Modelos
from Backend import Schemas


def crear_planta(
    db: Session,
    planta: Schemas.PlantaCreate
):
    # Verificar que el usuario exista
    usuario = db.query(Modelos.Usuario).filter(
        Modelos.Usuario.usr_id == planta.usr_id
    ).first()

    if usuario is None:
        raise HTTPException(
            status_code=400,
            detail="El usuario especificado no existe."
        )

    # Crear la nueva planta
    nueva_planta = Modelos.Planta(
        planta_nombre=planta.planta_nombre,
        usr_id=planta.usr_id,
        id_especie = obtener_o_crear_especie(
            db,
            planta.api_ref_id
        )    
    )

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
        datos: Schemas.PlantaUpdate
):
    planta = obtener_planta(db, planta_id)

    planta.planta_nombre = datos.planta_nombre
    planta.usr_id = datos.usr_id
    planta.id_especie = datos.id_especie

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

def obtener_o_crear_especie(
    db:Session,
    api_ref_id:int
):
    especie = db.query(
        Modelos.Especie
    ).filter(
        Modelos.Especie.api_ref_id == api_ref_id
    ).first()

    if especie:
        return especie.id_especie
    detalles = obtener_detalles(api_ref_id)
    nueva_especie = Modelos.Especie(

        api_ref_id = detalles["id"],

        nombre_cientifico = (
            detalles["scientific_name"][0]
            if detalles["scientific_name"]
            else None
        ),

        nombre_comun = detalles.get("common_name"),
        imagen = (
            detalles["default_image"]["thumbnail"]
            if detalles.get("default_image")
            else None
        ),
        origen = (
            ", ".join(detalles["origin"])
            if detalles.get("origin")
            else None
        ),

        nivel_riego = detalles.get("watering"),

        nivel_luz = (
            ", ".join(detalles["sunlight"])
            if detalles.get("sunlight")
            else None
        ),

        toxicidad = (
            "Sí"
            if detalles.get("poisonous_to_humans")
            else "No"
        ),

        fecha_cache = datetime.now()

    )

    db.add(nueva_especie)
    db.commit()
    db.refresh(nueva_especie)

    return nueva_especie.id_especie