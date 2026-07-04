
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine
from Modelos import Base

import CRUD
import Schemas
from database import SessionLocal

app = FastAPI() # crea el servidor

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal(); 
    try:
        yield db; 
    finally: 
        db.close(); 

@app.get("/plantas")
def obtener_plantas(
    db: Session = Depends(get_db)
): 
    return CRUD.obtener_plantas(db)

#CREAR PLANTA
@app.post(
    "/plantas",
    response_model=Schemas.PlantaResponse
)
def crear_planta(
    planta: Schemas.PlantaCreate,
    db: Session = Depends(get_db)
):

    return CRUD.crear_planta(
        db=db,
        planta=planta
    )

#obtener por id
@app.get(
    "/plantas/{planta_id}", #Parametro de ruta
    response_model=Schemas.PlantaResponse
)
def obtener_planta(
    planta_id: int,
    db: Session = Depends(get_db)
):

    return CRUD.obtener_planta(
        db=db,
        planta_id=planta_id
    )

#Actualizar planta
@app.put(
    "/plantas/{planta_id}",
    response_model=Schemas.PlantaResponse
)
def actualizar_planta(
    planta_id: int,
    datos: Schemas.PlantaUpdate,
    db: Session = Depends(get_db)
):

    return CRUD.actualizar_planta(
        db=db,
        planta_id=planta_id,
        datos=datos
    )

#Eliminar planta
@app.delete("/plantas/{planta_id}")
def eliminar_planta(
    planta_id: int,
    db: Session = Depends(get_db)
):

    CRUD.eliminar_planta(
        db=db,
        planta_id=planta_id
    )

    return {
        "mensaje": "Planta eliminada correctamente."
    }
