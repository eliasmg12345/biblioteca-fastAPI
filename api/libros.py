
#router encargado de exponer las rutas relacionadas con libros

from fastapi import APIRouter, Depends, HTTPException, Path
from typing import List
from sqlalchemy.orm import Session

from database import get_db
from services.libro_service import listar_libros, crear_libro, obtener_libro_por_id, actualizar_libro, eliminar_libro
from schemas import LibroRead, LibroCreate, LibroUpdate

#crear router con prefijo y etiqueta
router = APIRouter(
    prefix="/api/libros",
    tags=["libros"]
)

@router.get("/", response_model=List[LibroRead])
def obtener_libros(db: Session = Depends(get_db)):
    """
        endpoint para obtener todos los libros de la base de datos
        utiliza la capa de servicios para obtener los datos y devuelve una lista de libros en formato JSON
    """
    libros = listar_libros(db)
    return libros

#POST /api/libros
@router.post("/", response_model=LibroRead,status_code=201)
def crear_libro_endpoint(datos:LibroCreate, db: Session=Depends(get_db)):
    """
        endpoint para crear un nuevo libro en la base de datos
        recibe los datos del libro en formato JSON, utiliza la capa de servicios para crear el libro y devuelve el libro creado en formato JSON
    """
    nuevo_libro = crear_libro(db, datos)
    return nuevo_libro

#GET /api/libros/{id}
@router.get("/{id}", response_model=LibroRead)
def obtener_libro_enpoint(
    id: int= Path(..., gt=0, description="ID del libro a consultar"),
    db: Session = Depends(get_db)
):
    """
    Devuelve un libro especifico según su ID
    Lanza error 404 si no se encuentra el libro
    """
    libro = obtener_libro_por_id(db, id)
    if not libro:
        raise HTTPException(status_code=404, detail=f"Libro con ID {id} no encontrado")
    return libro

#PUT /api/libros/{id}
@router.put(
    "/{id}", 
    response_model=LibroRead,
    status_code=200
)
def actualizar_libro_endpoint(
    id: int = Path(..., gt=0, description="ID del libro a actualizar"),
    datos: LibroUpdate = None,
    db: Session = Depends(get_db)
):
    """
    Actualiza un libro existente en la base de datos
    Lanza error 404 si no se encuentra el libro
    """
    libro_actualizado = actualizar_libro(db, id, datos)
    if not libro_actualizado:
        raise HTTPException(
            status_code=404,
              detail=f"Libro con ID {id} no encontrado"
        )
    return libro_actualizado

#DELETE /api/libros/{id} (opcional)
@router.delete(
    "/{id}",
    status_code=204
)
def eliminar_libro_endpoint(
    id: int = Path(..., gt=0, description="ID del libro a eliminar"),
    db: Session = Depends(get_db)
):
    """
    Elimina un libro existente en la base de datos
    Lanza error 404 si no se encuentra el libro
    """
    resultado = eliminar_libro(db, id)
    
    if not resultado:
        raise HTTPException(
            status_code=404,
            detail=f"Libro con ID {id} no encontrado"
        )
    return None