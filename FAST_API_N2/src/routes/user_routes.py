"""
Endpoints de USUARIO
"""
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException
from src.config.database import get_db
from src.models.user.user_models import CreateUsuario, UsuarioResponse
from src.repository.usuario_repositorio import UsuarioRepository
from src.service.usuario_servicio import UsuarioService

user_router = APIRouter()


@user_router.post("/", tags=['usuario'], response_model=UsuarioResponse)
def crear_usuario(usuario: CreateUsuario, db: Session = Depends(get_db)):
    """
    Servicio de creacion de usuario
    """
    repo = UsuarioRepository(db)
    service = UsuarioService(repo)
    try:
        nuevo_usuario = service.crear_usuario(usuario)
        return nuevo_usuario
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
