from pydantic import BaseModel

class Capcom(BaseModel):
    nome: str
    genero: str
    ano: int
    tipo: str