from fastapi import APIRouter, Depends
from schemas.utilisateur_schema import UtilisateurCreate, UtilisateurUpdate
from schemas.eleve_schema import EleveCreate, EleveUpdate
from schemas.paiement_schema import PaiementCreate
from schemas.notification_schema import NotificationCreate
from schemas.delegation_schema import DelegationCreate
from services import admin_service
from utils.dependencies import require_admin

router = APIRouter(prefix="/admin", tags=["Admin"])

# -----------------------------------------------
# DASHBOARD
# -----------------------------------------------
@router.get("/dashboard")
def dashboard(current_user=Depends(require_admin)):
    return admin_service.get_dashboard()

# -----------------------------------------------
# ELEVES
# -----------------------------------------------
@router.get("/eleves")
def get_eleves(current_user=Depends(require_admin)):
    return admin_service.get_all_eleves()

@router.post("/eleves")
def add_eleve(data: EleveCreate, current_user=Depends(require_admin)):
    return admin_service.add_eleve(data)

@router.put("/eleves/{id_eleve}")
def update_eleve(id_eleve: int, data: EleveUpdate, current_user=Depends(require_admin)):
    return admin_service.update_eleve(id_eleve, data)

@router.delete("/eleves/{id_eleve}")
def delete_eleve(id_eleve: int, current_user=Depends(require_admin)):
    return admin_service.delete_eleve(id_eleve)

# -----------------------------------------------
# ENSEIGNANTS
# -----------------------------------------------
@router.get("/enseignants")
def get_enseignants(current_user=Depends(require_admin)):
    return admin_service.get_all_enseignants()

@router.post("/enseignants")
def add_enseignant(data: UtilisateurCreate, current_user=Depends(require_admin)):
    return admin_service.add_enseignant(data)

@router.delete("/enseignants/{id_enseignant}")
def delete_enseignant(id_enseignant: int, current_user=Depends(require_admin)):
    return admin_service.delete_enseignant(id_enseignant)

# -----------------------------------------------
# PAIEMENTS
# -----------------------------------------------
@router.get("/paiements")
def get_paiements(current_user=Depends(require_admin)):
    return admin_service.get_all_paiements()

@router.post("/paiements")
def add_paiement(data: PaiementCreate, current_user=Depends(require_admin)):
    return admin_service.add_paiement(data)

# -----------------------------------------------
# NOTIFICATIONS
# -----------------------------------------------
@router.post("/notifications/send")
def send_notification(data: NotificationCreate, current_user=Depends(require_admin)):
    return admin_service.send_notification(data)

# -----------------------------------------------
# DELEGATION
# -----------------------------------------------
@router.post("/enseignants/deleguer")
def deleguer(data: DelegationCreate, current_user=Depends(require_admin)):
    return admin_service.add_delegation(data)



# -----------------------------------------------
# CONTRIBUTIONS
# -----------------------------------------------
@router.get("/contributions")
def get_contributions(current_user=Depends(require_admin)):
    return admin_service.get_all_contributions()

@router.put("/contributions/{id_contribution}/confirmer")
def confirmer_contribution(id_contribution: int, current_user=Depends(require_admin)):
    return admin_service.confirmer_contribution(id_contribution)

# -----------------------------------------------
# RAPPORTS
# -----------------------------------------------
@router.get("/rapports")
def get_rapports(current_user=Depends(require_admin)):
    return admin_service.get_all_rapports()

# -----------------------------------------------
# ENSEIGNANTS — MODIFIER
# -----------------------------------------------
@router.put("/enseignants/{id_enseignant}")
def update_enseignant(id_enseignant: int, data: UtilisateurUpdate, current_user=Depends(require_admin)):
    return admin_service.update_enseignant(id_enseignant, data)


# -----------------------------------------------
# PARENTS
# -----------------------------------------------
@router.get("/parents")
def get_parents(current_user=Depends(require_admin)):
    return admin_service.get_all_parents()

@router.post("/parents")
def add_parent(data: UtilisateurCreate, current_user=Depends(require_admin)):
    return admin_service.add_enseignant(data)

@router.delete("/parents/{id_parent}")
def delete_parent(id_parent: int, current_user=Depends(require_admin)):
    return admin_service.delete_enseignant(id_parent)