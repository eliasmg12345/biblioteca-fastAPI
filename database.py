import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_HOST=os.getenv("DB_HOST")
DB_PORT=os.getenv("DB_PORT")    
DB_NAME=os.getenv("DB_NAME")

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(
    DATABASE_URL,
    echo=True #cambiar a False en producción para no mostrar las consultas SQL en la consola
)

#crear un sesion local por peticion
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
#clase base para los modelos
Base = declarative_base()

#dependecia para la fastapi: obtiene una sesion por peticion y la cierra al finalizar
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#prueba rapida de conexión: ejecutar con "python database.py"
if __name__ == "__main__":
    try:
        with engine.connect() as connection:
            print("Conexión a la base de datos exitosa")
    except Exception as e:
        print(f"Error al conectar a la base de datos: {e}")