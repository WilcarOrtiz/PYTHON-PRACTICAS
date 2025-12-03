"""
SERVICIOS USUARIO
"""
from src.models.user.user_models import CreateUsuario
from src.repository.usuario_repositorio import UsuarioRepository


class UsuarioService:
    """
    FUNCIONES DE SERVICIO
    """

    def __init__(self, repo: UsuarioRepository):
        self.repo = repo

    def crear_usuario(self, usuario: CreateUsuario):
        """
        Registrar usuario
        """
        res = self.repo.crear(usuario, "wilcardajajajdndihff")
        return res
