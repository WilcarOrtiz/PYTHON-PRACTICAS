"""
Modelos referentes a las movies
"""
import datetime
from enum import Enum
from pydantic import BaseModel, Field, field_validator


class GenreEnum(str, Enum):
    """
    enum referente a la categoria de los generes disponibles
    """
    ACCION = "Acción"
    COMEDIA = "Comedia"
    DRAMA = "Drama"
    CIENCIA_FICCION = "Ciencia Ficción"
    ANIMACION = "Animación"


class Movie(BaseModel):
    """
    Clase movie
    """
    id: int
    title: str
    year: int
    genre: str
    director: str
    rating: int
    duration_min: int
    cast: list[str]


movies: list[Movie] = []


class MovieCreate(BaseModel):
    """
    Modelo o esquema para la creacion de movies
    """
    id: int = Field(gt=0)
    title: str
    year: int = Field(le=datetime.date.today().year,  ge=1900,
                      default=datetime.date.today().year)
    genre: GenreEnum
    director: str = Field(max_length=20, min_length=5)
    rating: float = Field(ge=0, le=10)
    duration_min: int = Field(ge=0, default=0)
    cast: list[str]

    @field_validator('title')
    def validate_title(cls, value):  # pylint: disable=no-self-argument
        """
        Valida que el título tenga al menos 5 caracteres
        """
        if len(value) < 5:
            raise ValueError(
                'Title field must have a minimum length of 5 characters')
        if len(value) > 15:
            raise ValueError(
                'Title field must have a maximun length of 15 characters')
        return value


class MovieUpdate(BaseModel):
    """
    Esquema de edicion
    """
    title: str
    year: int
    genre: GenreEnum
    director: str
    rating: int
    duration_min: int
    cast: list[str]
