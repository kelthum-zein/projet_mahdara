from pydantic import BaseModel
from typing import Optional

# Creation d'un paiement
class PaiementCreate(BaseModel):
    id_eleve: int
    mois: int
    annee: int
    montant: float
    statut: Optional[str] = "En attente"  # Payé, En attente, Retard
    mode_paiement: Optional[str] = None   # Mobile Money, Espèces, Autre
    date_paiement: Optional[str] = None

# Modification d'un paiement
class PaiementUpdate(BaseModel):
    montant: Optional[float] = None
    statut: Optional[str] = None
    mode_paiement: Optional[str] = None
    date_paiement: Optional[str] = None

# Retour des donnees d'un paiement
class PaiementResponse(BaseModel):
    id_paiement: int
    id_eleve: int
    mois: int
    annee: int
    montant: float
    statut: str
    mode_paiement: Optional[str] = None
    date_paiement: Optional[str] = None