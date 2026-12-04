from pydantic import BaseModel
from typing import Optional

# Creation d'une contribution
class ContributionCreate(BaseModel):
    id_utilisateur: Optional[int] = None
    type_don: str  # General, AideEtudiant, SupportCours, Sadaqa
    montant: float
    numero_transfert: Optional[str] = None
    message_remerciement: Optional[str] = None
    date_contribution: str
    statut: Optional[str] = "En attente"  # Confirme, En attente
    commentaire: Optional[str] = None

# Modification d'une contribution
class ContributionUpdate(BaseModel):
    statut: Optional[str] = None
    commentaire: Optional[str] = None
    message_remerciement: Optional[str] = None

# Retour des donnees d'une contribution
class ContributionResponse(BaseModel):
    id_contribution: int
    id_utilisateur: Optional[int] = None
    type_don: str
    montant: float
    numero_transfert: Optional[str] = None
    message_remerciement: Optional[str] = None
    date_contribution: str
    statut: str
    commentaire: Optional[str] = None