from models import Character

characters_db: dict[int, Character] = {}
next_id = 1

def init_db():
    global next_id
    default_characters = [
        {"nombre": "Theron el Guerrero", "color_piel": "bronceado", "raza": "Humano",
         "fuerza": 90, "agilidad": 60, "magia": 20, "conocimiento": 50},
        {"nombre": "Lyra la Hechicera", "color_piel": "pálido", "raza": "Elfo",
         "fuerza": 30, "agilidad": 75, "magia": 95, "conocimiento": 85},
        {"nombre": "Brogg el Destructor", "color_piel": "verde", "raza": "Orco",
         "fuerza": 95, "agilidad": 40, "magia": 10, "conocimiento": 25},
        {"nombre": "Seraphina la Sabia", "color_piel": "dorado", "raza": "Ángel",
         "fuerza": 50, "agilidad": 80, "magia": 70, "conocimiento": 95},
    ]
    for data in default_characters:
        characters_db[next_id] = Character(id=next_id, **data)
        next_id += 1

init_db()
