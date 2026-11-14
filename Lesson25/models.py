from pydantic import BaseModel

class MoviCreate(BaseModel):
    title: str
    director: str

class Movi(MoviCreate):
    id: int