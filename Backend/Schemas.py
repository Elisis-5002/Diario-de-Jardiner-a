from pydantic import BaseModel
from datetime import date
from typing import Optional

#Se crean dos schemas por entidad pq uno es lo que el usuario envia y otro lo que la API responde

class UsuarioCreate(BaseModel):
    nombre: str
    correo: str
    password: str

class Usuario(BaseModel):
    usr_id: int
    nombre: str
    correo: str
    fecha_registro: date

    class Config:
        from_attributes = True    

class EspecieCreate(BaseModel):
    nombre_cientifico: str
    nombre_comun: str
    origen: Optional[str] = None
    simbolismo: Optional[str] = None
    usos: Optional[str] = None
    nivel_riego: Optional[str] = None
    nivel_luz: Optional[str] = None
    toxicidad: Optional[str] = None

class Especie(BaseModel):
    id_especie: int
    nombre_cientifico: str
    nombre_comun: str
    imagen: Optional[str]
    origen: Optional[str]
    simbolismo: Optional[str]
    usos: Optional[str]
    nivel_riego: Optional[str]
    nivel_luz: Optional[str]
    toxicidad: Optional[str]

    class Config:
        from_attributes = True

class PlantaCreate(BaseModel):
    planta_nombre: str
    usr_id: int  
    api_ref_id: int
    
class PlantaResponse(BaseModel):
    planta_id: int
    planta_nombre: str
    planta_fecha: date
    usr_id: int
    id_especie: int

    class Config:
        from_attributes = True

class PlantaUpdate(BaseModel):
    planta_nombre: str
    usr_id: int
    id_especie: int

class RiegoCreate(BaseModel):
    fecha_riego: date
    cant_agua: int
    observaciones: Optional[str] = None
    planta_id: int

class Riego(BaseModel):
    riego_id: int
    fecha_riego: date
    cant_agua: int
    observaciones: Optional[str]
    planta_id: int

    class Config:
        from_attributes = True   

class NotaCreate(BaseModel):
    texto: str
    planta_id: int

class Nota(BaseModel):
    id_nota: int
    fecha_nota: date
    texto: str
    planta_id: int

    class Config:
        from_attributes = True

class FertilizacionCreate(BaseModel):
    tipo_fert: str
    observaciones: Optional[str] = None
    planta_id: int

class Fertilizacion(BaseModel):
    id_fert: int
    fecha_fert: date
    tipo_fert: str
    observaciones: Optional[str]
    planta_id: int

    class Config:
        from_attributes = True

class FotoCreate(BaseModel):
    url_imagen: str
    comentario: Optional[str] = None
    planta_id: int

class Foto(BaseModel):
    id_foto: int
    url_imagen: str
    fecha_foto: date
    comentario: Optional[str]
    planta_id: int

    class Config:
        from_attributes = True