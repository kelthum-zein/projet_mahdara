from pydantic import BaseModel
from typing import Optional

# Creation d'une evaluation hebdomadaire
class EvaluationCreate(BaseModel):
    id_eleve: int
    date_evaluation: str
    id_hizb_evalue: Optional[int] = None
    thum_debut_evalue: Optional[int] = None
    thum_fin_evalue: Optional[int] = None
    score: str  # Excellent, Très bon, Bon, Passable, Faible
    commentaire: Optional[str] = None

# Modification d'une evaluation
class EvaluationUpdate(BaseModel):
    id_hizb_evalue: Optional[int] = None
    thum_debut_evalue: Optional[int] = None
    thum_fin_evalue: Optional[int] = None
    score: Optional[str] = None
    commentaire: Optional[str] = None

# Retour des donnees d'une evaluation
class EvaluationResponse(BaseModel):
    id_evaluation: int
    id_eleve: int
    date_evaluation: str
    id_hizb_evalue: Optional[int] = None
    thum_debut_evalue: Optional[int] = None
    thum_fin_evalue: Optional[int] = None
    score: Optional[str] = None
    commentaire: Optional[str] = None