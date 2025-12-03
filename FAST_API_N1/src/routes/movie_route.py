"""
Endpoint de Movies
"""
from typing import List
from fastapi import Path, Query, APIRouter
from fastapi.responses import JSONResponse
from ..models.movie_model import GenreEnum, Movie, MovieCreate, MovieUpdate

movies: list[Movie] = []

movie_router = APIRouter()


@movie_router.get('/', tags=['Movie'], status_code=200, response_description="Debe devolver una respuesta exitosa")
def get_movies() -> List[Movie]:
    """
    obtener todas las peliculas
    """
    content = [movie.model_dump() for movie in movies]
    return JSONResponse(content=content, status_code=200)


@movie_router.get('/{id}', tags=['Movie'])
def get_movie(id: int = Path(gt=0)) -> Movie | dict:
    """
    obtener una pelicula por id
    """
    for movie in movies:
        if movie.id == id:
            content = movie.model_dump()
            return JSONResponse(content=content, status_code=200)
    return JSONResponse(content={}, status_code=404)


@movie_router.get('/by_category', tags=['Movie'])
def get_movie_by_category(genre: GenreEnum = Query(..., description="Categoría de la película")) -> Movie | dict:
    """
    obtener una pelicula por categoria
    """
    for movie in movies:
        if movie.genre.lower() == genre.lower():
            content = movie.model_dump()
            return JSONResponse(content=content, status_code=200)

    return JSONResponse(content={}, status_code=404)


@movie_router.post('/', tags=['Movie'])
def create_movie(movie: MovieCreate) -> List[Movie]:
    """
    Registrar una pelicula
    """
    movies.append(movie)
    content = [movie.model_dump() for movie in movies]
    return JSONResponse(content=content, status_code=201)
    # Por si quieres redireccionar
    # return RedirectResponse('', status_code=303)


@movie_router.put('/{id}', tags=['Movie'])
def update_movie(id: int, movie: MovieUpdate) -> List[Movie]:
    """
    Actualizar una pelicula
    """
    for movie_udapte in movies:
        if movie_udapte.id == id:
            movie_udapte.title = movie.title
            movie_udapte.year = movie.year
            movie_udapte.genre = movie.genre
            movie_udapte.director = movie.director
            movie_udapte.rating = movie.rating
            movie_udapte.duration_min = movie.duration_min
            movie_udapte.cast = movie.cast
    content = [movie.model_dump() for movie in movies]
    return JSONResponse(content=content)


@movie_router.delete('/{id}', tags=['Movie'])
def delete_movie(id: int) -> List[Movie]:
    """
    Eliminar una pelicula segun su ID
    """
    for movie in movies[:]:  # crea una copia superficial
        if movie.id == id:
            movies.remove(movie)
    content = [movie.model_dump() for movie in movies]
    return JSONResponse(content=content, status_code=200)
