from pydantic import BaseModel
from typing import Optional

# Enregistrement d'une presence
class PresenceCreate(BaseModel):
    id_eleve: int
    date_presence: str
    etat: str  # present, absent

# Modification d'une presence
class PresenceUpdate(BaseModel):
    etat: Optional[str] = None
    justification: Optional[str] = None

# Retour des donnees d'une presence
class PresenceResponse(BaseModel):
    id_presence: int
    id_eleve: int
    date_presence: str
    etat: str
    justification: Optional[str] = None