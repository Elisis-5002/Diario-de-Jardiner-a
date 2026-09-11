from Backend.database import SessionLocal
from Backend.Modelos import Usuario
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

    print("Datos de prueba insertados correctamente.")

finally:
    db.close()