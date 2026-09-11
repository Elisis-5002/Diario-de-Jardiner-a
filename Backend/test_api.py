from ServiciosAPI.perenual_service import obtener_detalles
import json

datos = obtener_detalles(1)

print(
    json.dumps(
        datos,
        indent=4,
        ensure_ascii=False
    )
)