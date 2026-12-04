from pydantic import BaseModel
from typing import Optional

# عند إضافة طالب جديد
class EleveCreate(BaseModel):
    nom: str
    date_naissance: Optional[str] = None
    niveau: Optional[str] = "Moyen"
    id_parent: Optional[int] = None
    id_enseignant: Optional[int] = None
    hizb_actuel: Optional[int] = 1
    thum_actuel: Optional[int] = 1
    progression_cible: Optional[float] = 1

# عند تعديل طالب
class EleveUpdate(BaseModel):
    nom: Optional[str] = None
    niveau: Optional[str] = None
    id_parent: Optional[int] = None
    id_enseignant: Optional[int] = None
    hizb_actuel: Optional[int] = None
    thum_actuel: Optional[int] = None
    progression_cible: Optional[float] = None

# عند إرجاع بيانات طالب
class EleveResponse(BaseModel):
    id_eleve: int
    nom: str
    niveau: str
    hizb_actuel: int
    thum_actuel: int
    progression_cible: float