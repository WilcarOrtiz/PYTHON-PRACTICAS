"""
importaciones
"""
from fastapi import FastAPI, Query, Request, Response, Depends
from fastapi.responses import FileResponse, JSONResponse, PlainTextResponse
from src.routes.movie_route import movie_router

app = FastAPI()
app.title = "FastAPI"
app.version = "1.0.0"


@app.middleware('http')
async def HttpErrorHandler(request: Request, call_next) -> Response | JSONResponse:
    """
    Middleware hecho con FASTAPI
    """
    print("Middleware corriendo")
    return await call_next(request)


@app.get('/', tags=['Home'])
def home():
    """
    Home
    """
    return PlainTextResponse(content='Home')


# Fapp.add_middleware(HTTPErrorHandler)  cuando el middleware lo hacemos nativamente sin FastAPI
app.include_router(prefix='/movies', router=movie_router)


@app.get('/file/', tags=['file'])
def get_file():
    """
    Cuando retornas un archivo
    """
    return FileResponse('requirements.txt', status_code=200)
