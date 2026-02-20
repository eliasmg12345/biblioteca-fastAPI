# Esquemas Pydantic para la validacion de datos  y respuestas
from pydantic import BaseModel, Field, field_validator
from typing import Optional

class LibroBase(BaseModel):
    titulo:str=Field(...,min_length=1, description="Titulo del libro")
    autor:str=Field(...,min_length=1, description="Autor del libro")
    rating:int=Field(
        ..., ge=1,le=5,
        description="Calificación del 1 al 5"
    )

    #validacion adicional opcional
    @field_validator("titulo","autor")
    def no_vacios(cls,valor):
        if not valor.strip():
            raise ValueError("el campo no puede estar vacio")
        return valor

class LibroCreate(LibroBase):
    """
    Esquema para crear un libro
    Hereda validaciones de LibroBase
    """
    pass

class LibroUpdate(BaseModel):
    titulo:Optional[str]=Field(None, min_length=1)
    autor:Optional[str]=Field(None, min_length=1)
    rating:Optional[int]=Field(None, ge=1, le=5)

    @field_validator("titulo","autor")
    def no_vacios_opcional(cls,valor):
        if valor is not None and not valor.strip():
            raise ValueError("el campo no puede estar vacio")
        return valor


class LibroRead(BaseModel):
    """
    ESquema para las respuestas del API
    Incluye el ID del libro
    """

    id:int
    titulo:str
    autor:str
    rating:int

    #Permite devolver objetos ORM directamente
    model_config = {
        "from_attributes": True #esto permite convertir un objeto del tipo sqlalchemy a un objeto de tipo LibroRead sin necesidad de convertirlo manualmente al tipo pydantic
    }