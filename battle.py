from fastapi import APIRouter, HTTPException
from models import Character
import database as db
import random

router = APIRouter()

def calcular_poder(personaje: Character) -> dict:
    """
    Lógica de combate:
    - Fuerza (40%): daño físico base
    - Agilidad (25%): evasión y velocidad de ataque
    - Magia (25%): ataques especiales y hechizos
    - Conocimiento (10%): bonus estratégico y críticos
    """
    daño_fisico = personaje.fuerza * 0.40
    evasion = personaje.agilidad * 0.25
    ataque_magico = personaje.magia * 0.25
    bonus_estrategia = personaje.conocimiento * 0.10

    variacion = random.uniform(0.90, 1.10)
    poder_total = (daño_fisico + evasion + ataque_magico + bonus_estrategia) * variacion

    return {
        "daño_fisico": round(daño_fisico, 2),
        "evasion": round(evasion, 2),
        "ataque_magico": round(ataque_magico, 2),
        "bonus_estrategia": round(bonus_estrategia, 2),
        "poder_total": round(poder_total, 2)
    }

def _punto_fuerte(personaje: Character) -> str:
    atributos = {
        "fuerza brutal": personaje.fuerza,
        "agilidad excepcional": personaje.agilidad,
        "poder mágico": personaje.magia,
        "conocimiento táctico": personaje.conocimiento
    }
    return max(atributos, key=atributos.get)

@router.post("/{id1}/vs/{id2}")
def simular_batalla(id1: int, id2: int):
    """Simula una batalla entre dos personajes dados sus IDs."""
    if id1 == id2:
        raise HTTPException(status_code=400, detail="Un personaje no puede luchar contra sí mismo")

    personaje1 = db.characters_db.get(id1)
    personaje2 = db.characters_db.get(id2)

    if not personaje1:
        raise HTTPException(status_code=404, detail=f"Personaje con ID {id1} no encontrado")
    if not personaje2:
        raise HTTPException(status_code=404, detail=f"Personaje con ID {id2} no encontrado")

    stats1 = calcular_poder(personaje1)
    stats2 = calcular_poder(personaje2)

    if stats1["poder_total"] > stats2["poder_total"]:
        ganador = personaje1.nombre
        perdedor = personaje2.nombre
        diferencia = round(stats1["poder_total"] - stats2["poder_total"], 2)
        descripcion = f"{personaje1.nombre} dominó el combate con su {_punto_fuerte(personaje1)}"
    elif stats2["poder_total"] > stats1["poder_total"]:
        ganador = personaje2.nombre
        perdedor = personaje1.nombre
        diferencia = round(stats2["poder_total"] - stats1["poder_total"], 2)
        descripcion = f"{personaje2.nombre} dominó el combate con su {_punto_fuerte(personaje2)}"
    else:
        ganador = "Empate"
        perdedor = "Ninguno"
        diferencia = 0
        descripcion = "Ambos guerreros se igualaron en poder. El combate terminó en empate."

    return {
        "resultado": {
            "ganador": ganador,
            "perdedor": perdedor,
            "diferencia_de_poder": diferencia,
            "descripcion": descripcion
        },
        "combatiente_1": {
            "id": personaje1.id,
            "nombre": personaje1.nombre,
            "raza": personaje1.raza,
            "estadisticas_combate": stats1
        },
        "combatiente_2": {
            "id": personaje2.id,
            "nombre": personaje2.nombre,
            "raza": personaje2.raza,
            "estadisticas_combate": stats2
        },
        "resumen_combate": (
            f"{personaje1.nombre} ({personaje1.raza}) VS {personaje2.nombre} ({personaje2.raza}) | "
            f"Poder: {stats1['poder_total']} vs {stats2['poder_total']} | "
            f"Ganador: {ganador}"
        )
    }
