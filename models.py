from pydantic import BaseModel, Field
from typing import Optional

class CharacterBase(BaseModel):
    nombre: str = Field(..., example="Aragorn")
    color_piel: str = Field(..., example="claro")
    raza: str = Field(..., example="Humano")
    fuerza: int = Field(..., ge=1, le=100, example=80)
    agilidad: int = Field(..., ge=1, le=100, example=70)
    magia: int = Field(..., ge=1, le=100, example=30)
    conocimiento: int = Field(..., ge=1, le=100, example=60)

class CharacterCreate(CharacterBase):
    pass

class CharacterUpdate(BaseModel):
    nombre: Optional[str] = None
    color_piel: Optional[str] = None
    raza: Optional[str] = None
    fuerza: Optional[int] = Field(None, ge=1, le=100)
    agilidad: Optional[int] = Field(None, ge=1, le=100)
    magia: Optional[int] = Field(None, ge=1, le=100)
    conocimiento: Optional[int] = Field(None, ge=1, le=100)

class Character(CharacterBase):
    id: int

    class Config:
        from_attributes = True
