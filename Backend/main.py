from fastapi import FastAPI, Depends, HTTPException 
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session 
from Backend import CRUD
from Backend import Schemas
from Backend import Modelos
from Backend.database import engine
from Backend.database import SessionLocal
from Backend.Modelos import Base
from Backend.ServiciosAPI.perenual_service import buscar_planta

app = FastAPI() # crea el servidor
origins = [
    "http://127.0.0.1:5500"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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

#Crear planta
@app.post(
    "/plantas",
    response_model=Schemas.PlantaResponse
)
def crear_planta(
    planta: Schemas.PlantaCreate,
    db: Session = Depends(get_db)
):
    return CRUD.crear_planta(db, planta)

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

@app.get("/buscar_especie")
def buscar_especie(nombre: str):

    return buscar_planta(nombre)
