"""
REPOSITORIO USUARIO
"""
from sqlalchemy.orm import Session

from src.models.user.user_db import UsuarioDB
from src.models.user.user_models import CreateUsuario


class UsuarioRepository:
    """
    METODOS DE REPOSITORIO
    """

    def __init__(self, db: Session):
        self.db = db

    def crear(self, usuario: CreateUsuario, hashed_password: str) -> UsuarioDB:
        """
        Creacion de usuario en base de datos
        """
        usuario_db = UsuarioDB(
            identificacion=usuario.identificacion,
            username=usuario.username,
            email=usuario.email,
            password=hashed_password
        )
        self.db.add(usuario_db)
        self.db.commit()
        self.db.refresh(usuario_db)
        return usuario_db