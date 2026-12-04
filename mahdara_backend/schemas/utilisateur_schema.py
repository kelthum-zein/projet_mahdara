from pydantic import BaseModel
from typing import Optional

# Creation d'un nouvel utilisateur
class UtilisateurCreate(BaseModel):
    nom: str
    email: str
    mot_de_passe: str
    role: str  # admin, enseignant, parent, assistant
    telephone: Optional[str] = None
    actif: Optional[int] = 1

# Modification d'un utilisateur
class UtilisateurUpdate(BaseModel):
    nom: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None
    telephone: Optional[str] = None
    actif: Optional[int] = None

# Retour des donnees d'un utilisateur
class UtilisateurResponse(BaseModel):
    id_utilisateur: int
    nom: str
    email: str
    role: str
    telephone: Optional[str] = None
    actif: int