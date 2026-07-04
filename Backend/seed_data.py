from database import SessionLocal
from Modelos import (
    Usuario,
    Especie,
    Planta,
    Riego,
    Nota,
    Foto,
    Fertilizacion
)
from datetime import date

db = SessionLocal()

try:
    # Crear usuario
    usuario = Usuario(
        nombre="Elisa Bailón",
        correo="elisa@gmail.com",
        password_hash="123456"
    )

    db.add(usuario)
    db.commit()
    db.refresh(usuario)

    # Crear especie
    especie = Especie(
        nombre_cientifico="Aloe vera",
        nombre_comun="Sábila",
        origen="Península arábiga",
        simbolismo="Protección y sanación",
        usos="Medicinal y cosmético",
        nivel_riego="Bajo",
        nivel_luz="Indirecta brillante",
        toxicidad="Levemente tóxica para mascotas"
    )

    db.add(especie)
    db.commit()
    db.refresh(especie)

    # Crear planta
    planta = Planta(
        planta_nombre="Mi Sábila",
        usr_id=usuario.usr_id,
        id_especie=especie.id_especie
    )

    db.add(planta)
    db.commit()
    db.refresh(planta)

    # Crear riego
    riego = Riego(
        fecha_riego=date.today(),
        cant_agua=250,
        observaciones="La tierra estaba completamente seca.",
        planta_id=planta.planta_id
    )

    db.add(riego)

    # Crear nota
    nota = Nota(
        texto="Le salió una nueva hoja.",
        planta_id=planta.planta_id
    )

    db.add(nota)

    # Crear foto
    foto = Foto(
        url_imagen="imagenes/sabila_1.jpg",
        comentario="Foto inicial de la planta.",
        planta_id=planta.planta_id
    )

    db.add(foto)

    # Crear fertilización
    fertilizacion = Fertilizacion(
        tipo_fert="Humus de lombriz",
        observaciones="Primera fertilización.",
        planta_id=planta.planta_id
    )

    db.add(fertilizacion)

    db.commit()

    print("Datos de prueba insertados correctamente.")

finally:
    db.close()