from Backend.database import engine, Base
import Modelos

print("Tablas registradas:")
print(Base.metadata.tables.keys())

Base.metadata.create_all(bind=engine)

print("Base de datos creada.")