from pydantic import BaseModel
from typing import Optional

# Creation d'un rapport mensuel
class RapportCreate(BaseModel):
    id_eleve: int
    mois: int
    annee: int
    taux_presence: Optional[float] = None
    hizb_debut_mois: Optional[int] = None
    thum_debut_mois: Optional[int] = None
    hizb_fin_mois: Optional[int] = None
    thum_fin_mois: Optional[int] = None
    nombre_thums_memorises: Optional[float] = None
    evaluations: Optional[str] = None
    commentaire: Optional[str] = None

# Modification d'un rapport
class RapportUpdate(BaseModel):
    taux_presence: Optional[float] = None
    hizb_fin_mois: Optional[int] = None
    thum_fin_mois: Optional[int] = None
    nombre_thums_memorises: Optional[float] = None
    evaluations: Optional[str] = None
    commentaire: Optional[str] = None

# Retour des donnees d'un rapport
class RapportResponse(BaseModel):
    id_rapport: int
    id_eleve: int
    mois: int
    annee: int
    taux_presence: Optional[float] = None
    hizb_debut_mois: Optional[int] = None
    thum_debut_mois: Optional[int] = None
    hizb_fin_mois: Optional[int] = None
    thum_fin_mois: Optional[int] = None
    nombre_thums_memorises: Optional[float] = None
    evaluations: Optional[str] = None
    commentaire: Optional[str] = None