from fastapi import FastAPI, Path, Query, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional, List
from typing_extensions import Annotated

app = FastAPI()

class videojuego(BaseModel):
    titulo: Annotated[str, Field(min_length=2, max_length=50)]
    genero: Annotated[str, Field(min_length=3, max_length=20)]
    puntuacion: Annotated[int, Field(ge=0, le=10)]

class videojuego_nuevo(videojuego):
    id: Annotated[int, Field(gt=0)]

class videojuego_out(videojuego):
    id: int

db = [
    {"id": 1, "titulo": "farming simulator 25", "genero": "simulacion", "puntuacion": 9},
    {"id": 2, "titulo": "red dead redemption 2", "genero": "accion", "puntuacion": 10},
    {"id": 3, "titulo": "terraria", "genero": "supervivencia", "puntuacion": 8},
    {"id": 4, "titulo": "league of legends", "genero": "moba", "puntuacion": 7},
    {"id": 5, "titulo": "counter strike 2", "genero": "shooter", "puntuacion": 9},
    {"id": 6, "titulo": "minecraft", "genero": "sandbox", "puntuacion": 10}
]

id_param = Annotated[int, Path(gt=0)]
genero_param = Annotated[Optional[str], Query(min_length=3, max_length=20)]

errores = {
    404: {"description": "no encontrado"},
    400: {"description": "error en la solicitud"}
}

@app.get("/juegos", response_model=List[videojuego_out])
def get_todos(genero: genero_param = None):
    if genero:
        return [j for j in db if j["genero"].lower() == genero.lower()]
    return db

@app.get("/juegos/{juego_id}", response_model=videojuego_out, responses=errores)
def get_uno(juego_id: id_param):
    for j in db:
        if j["id"] == juego_id:
            return j
    raise HTTPException(status_code=404, detail="juego no encontrado")

@app.post("/juegos", response_model=videojuego_out, status_code=201, responses=errores)
def guardar(nuevo: videojuego_nuevo):
    if any(j["id"] == nuevo.id for j in db):
        raise HTTPException(status_code=400, detail="el id ya existe")
    db.append(nuevo.dict())
    return nuevo

@app.put("/juegos/{juego_id}", response_model=videojuego_out, responses=errores)
def actualizar(juego_id: id_param, data: videojuego):
    for i, j in enumerate(db):
        if j["id"] == juego_id:
            db[i].update(data.dict())
            return db[i]
    raise HTTPException(status_code=404, detail="juego no encontrado")

@app.delete("/juegos/{juego_id}", response_model=videojuego_out, responses=errores)
def borrar(juego_id: id_param):
    for i, j in enumerate(db):
        if j["id"] == juego_id:
            return db.pop(i)
    raise HTTPException(status_code=404, detail="juego no encontrado")