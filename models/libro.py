from sqlalchemy import Column, Integer, String
from database import Base

#Libro extende de la clase Base de SQLAlchemy, lo que le permite mapearse a una tabla en la base de datos
class Libro(Base):
    __tablename__ = "libros" #nombre de la tabla en la base de datos

    id = Column(Integer, primary_key=True, autoincrement=True) #columna id, clave primaria y con índice
    titulo = Column(String(255), nullable=False, index=True) #columna titulo, con índice para búsquedas rápidas
    autor = Column(String(255), nullable=False, index=True) #columna autor, con índice para búsquedas rápidas
    rating = Column(Integer, nullable=False) #columna rating, sin índice

    
