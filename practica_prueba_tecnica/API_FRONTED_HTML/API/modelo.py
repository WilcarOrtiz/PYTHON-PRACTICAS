"""
MODELO
"""
from pydantic import BaseModel, EmailStr, Field

class Usuario(BaseModel):
    """
    MOdelo Clase Usuario
    """
    nombre: str = Field(max_length=20, min_length=3)
    edad: int = Field(ge=1, le=110)
    correo: EmailStr