"""
API
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import EmailStr
from API.modelo import Usuario

app = FastAPI()

usuarios: list[Usuario] = []

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/usuarios", tags=["usuario"], response_model=Usuario)
def registrar_usuario(informacion: Usuario):
    """
    Registrar usuario
    """
    for u in usuarios:
        if u.correo == informacion.correo:
            raise HTTPException(status_code=400, detail="El correo ya está registrado")
    if any(char.isdigit() for char in informacion.nombre):
        raise HTTPException(status_code=400, detail="El nombre no puede contener números")

    usuarios.append(informacion)
    return informacion

@app.get("/usuarios", tags=["usuario"])
def listar_usuarios() -> list[Usuario]:
    """
    Listar todos los usuarios del sistema
    """
    return usuarios

@app.delete("/usuarios/{correo}", tags=["usuario"])
def eliminar_usuario(correo: EmailStr) -> list[Usuario]:
    """
    Eliminar un usuario por su correo
    """
    for u in usuarios[:]:
        if u.correo == correo:
            usuarios.remove(u)
            return usuarios

    raise HTTPException(status_code=404, detail="El correo no está registrado")

@app.put("/usuarios/{correo}", tags=["usuario"])
def editar_usuario(correo: EmailStr, informacion: Usuario) -> list[Usuario]:
    """
    Eliminar un usuario por su correo
    """
    for u in usuarios:
        if u.correo == correo:
            u.nombre = informacion.nombre
            u.edad=informacion.edad
            return usuarios

    raise HTTPException(status_code=404, detail="El correo no está registrado")
