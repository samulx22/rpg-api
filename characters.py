from fastapi import APIRouter, HTTPException
from models import Character, CharacterCreate, CharacterUpdate
import database as db

router = APIRouter()

@router.post("/", response_model=Character, status_code=201)
def crear_personaje(personaje: CharacterCreate):
    """Crea un nuevo personaje."""
    nuevo = Character(id=db.next_id, **personaje.model_dump())
    db.characters_db[db.next_id] = nuevo
    db.next_id += 1
    return nuevo

@router.get("/", response_model=list[Character])
def listar_personajes():
    """Lista todos los personajes registrados."""
    return list(db.characters_db.values())

@router.get("/{personaje_id}", response_model=Character)
def obtener_personaje(personaje_id: int):
    """Obtiene un personaje por su ID."""
    personaje = db.characters_db.get(personaje_id)
    if not personaje:
        raise HTTPException(status_code=404, detail=f"Personaje con ID {personaje_id} no encontrado")
    return personaje

@router.put("/{personaje_id}", response_model=Character)
def actualizar_personaje(personaje_id: int, datos: CharacterUpdate):
    """Actualiza los datos de un personaje existente."""
    personaje = db.characters_db.get(personaje_id)
    if not personaje:
        raise HTTPException(status_code=404, detail=f"Personaje con ID {personaje_id} no encontrado")
    datos_actualizados = datos.model_dump(exclude_none=True)
    personaje_actualizado = personaje.model_copy(update=datos_actualizados)
    db.characters_db[personaje_id] = personaje_actualizado
    return personaje_actualizado

@router.delete("/{personaje_id}")
def eliminar_personaje(personaje_id: int):
    """Elimina un personaje por su ID."""
    if personaje_id not in db.characters_db:
        raise HTTPException(status_code=404, detail=f"Personaje con ID {personaje_id} no encontrado")
    del db.characters_db[personaje_id]
    return {"mensaje": f"Personaje con ID {personaje_id} eliminado correctamente"}
