from pydantic import BaseModel
from typing import Optional

# Creation d'une delegation
class DelegationCreate(BaseModel):
    id_enseignant_principal: int
    id_enseignant_delegue: int
    date_debut: str
    date_fin: Optional[str] = None
    actif: Optional[int] = 1

# Modification d'une delegation
class DelegationUpdate(BaseModel):
    date_fin: Optional[str] = None
    actif: Optional[int] = None

# Retour des donnees d'une delegation
class DelegationResponse(BaseModel):
    id_delegation: int
    id_enseignant_principal: int
    id_enseignant_delegue: int
    date_debut: str
    date_fin: Optional[str] = None
    actif: int