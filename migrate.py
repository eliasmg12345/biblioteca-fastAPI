import os
from dotenv import load_dotenv
from alembic.config import Config
from alembic import command
import psycopg2

load_dotenv()

DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_HOST=os.getenv("DB_HOST")
DB_PORT=os.getenv("DB_PORT")    
DB_NAME=os.getenv("DB_NAME")

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

#verificar si existe la base de datos y si existe la tabla alembic_version
def limpiar_alembic_version():
    try:
        connection = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            dbname=DB_NAME
        )
        cursor = connection.cursor()
        cursor.execute("SELECT to_regclass('public.alembic_version');")
        result = cursor.fetchone()
        if result[0] is not None:
            print("La tabla alembic_version existe, eliminándola...")
            cursor.execute("DROP TABLE public.alembic_version;")
            connection.commit()
            print("Tabla alembic_version eliminada.")
        else:
            print("La tabla alembic_version no existe, no es necesario eliminarla.")
    except Exception as e:
        print(f"Error al conectar a la base de datos o eliminar la tabla: {e}")
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'connection' in locals():
            connection.close()

#ejecutar la migracion automatica
def ejecutar_migracion():
    alembic_cfg = Config("alembic.ini")
    print("Generando migración automática...")
    command.revision(alembic_cfg, autogenerate=True, message="Init libros")

    print("Aplicando migración (upgrade head)")
    command.upgrade(alembic_cfg, "head")
    print("Migración ejecutada exitosamente.")

if __name__ == "__main__":
    limpiar_alembic_version()
    ejecutar_migracion()