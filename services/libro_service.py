#capa de servicios encargada de la logica relacionada con libros

from sqlalchemy.orm import Session
from models.libro import Libro
from schemas import LibroCreate, LibroUpdate

def listar_libros(db: Session):
    """
    Devuelve una lista de todos los libros en la base de datos
    parametros:
        db: Session de SQLAlchemy para interactuar con la base de datos
    Retorna:
        lista de instancias del modelo Libro
    """

    return db.query(Libro).all()

def crear_libro(db: Session, datos: LibroCreate):

    nuevo_libro=Libro(
        titulo=datos.titulo,
        autor=datos.autor,
        rating=datos.rating
    )    

    #guardar en la base de datos
    db.add(nuevo_libro)
    db.commit()
    db.refresh(nuevo_libro)

    return nuevo_libro

def obtener_libro_por_id(db: Session, libro_id: int):
    """
    Devuelve un libro por su ID
    parametros:
        db: Session de SQLAlchemy para interactuar con la base de datos
        libro_id: ID del libro a buscar
    Retorna:
        instancia del modelo Libro o None si no se encuentra
    """
    return db.query(Libro).filter(Libro.id == libro_id).first()

def actualizar_libro(db: Session, id:int, datos:LibroUpdate):
    """
    Actualiza un libro existente en la base de datos
    parametros:
        db: Session de SQLAlchemy para interactuar con la base de datos
        id: ID del libro a actualizar
        datos: instancia de LibroUpdate con los nuevos datos del libro
    Retorna:
        instancia actualizada del modelo Libro o None si no se encuentra el libro
    """
    libro = obtener_libro_por_id(db, id)
    if not libro:
        return None
    
    #actualización parcial: solo los campos enviados
    if datos.titulo is not None:
        libro.titulo = datos.titulo
    if datos.autor is not None:
        libro.autor = datos.autor
    if datos.rating is not None:
        libro.rating = datos.rating
    
    db.commit()
    db.refresh(libro)

    return libro

def eliminar_libro(db: Session, id:int):
    """
    Elimina un libro de la base de datos
    parametros:
        db: Session de SQLAlchemy para interactuar con la base de datos
        id: ID del libro a eliminar
    Retorna:
        True si se eliminó el libro, False si no se encontró el libro
    """
    libro = obtener_libro_por_id(db, id)
    if not libro:
        return False
    
    db.delete(libro)
    db.commit()
    
    return True