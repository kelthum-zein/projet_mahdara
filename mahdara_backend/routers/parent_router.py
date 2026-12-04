# routers/parent_router.py
# Routes API pour les fonctionnalites du parent

from fastapi import APIRouter, Depends
from utils.dependencies import require_parent
from services.parent_service import (
    get_enfants,
    get_enfant_progression,
    get_enfant_presences,
    get_enfant_evaluations,
    get_rapport_mensuel,
    get_paiements,
    create_paiement,
    create_contribution,
    get_contributions,
    get_notifications,
    marquer_notification_lue,
    marquer_toutes_notifications_lues
)
from schemas.paiement_schema import PaiementCreate
from schemas.contribution_schema import ContributionCreate

router = APIRouter(prefix="/parent", tags=["Parent"])

# ================================================
# SECTION 1 : ENFANTS
# ================================================

# -----------------------------------------------
# Recuperer tous les enfants du parent
# -----------------------------------------------
@router.get("/enfants")
def route_get_enfants(current_user: dict = Depends(require_parent)):
    return get_enfants(current_user)

# ================================================
# SECTION 2 : PROGRESSION
# ================================================

# -----------------------------------------------
# Recuperer la progression d'un enfant
# -----------------------------------------------
@router.get("/enfant/{id_eleve}/progression")
def route_get_progression(
    id_eleve: int,
    current_user: dict = Depends(require_parent)
):
    return get_enfant_progression(id_eleve, current_user)

# ================================================
# SECTION 3 : PRESENCES
# ================================================

# -----------------------------------------------
# Recuperer les presences d'un enfant
# -----------------------------------------------
@router.get("/enfant/{id_eleve}/presences")
def route_get_presences(
    id_eleve: int,
    current_user: dict = Depends(require_parent)
):
    return get_enfant_presences(id_eleve, current_user)

# ================================================
# SECTION 4 : EVALUATIONS
# ================================================

# -----------------------------------------------
# Recuperer les evaluations d'un enfant
# -----------------------------------------------
@router.get("/enfant/{id_eleve}/evaluations")
def route_get_evaluations(
    id_eleve: int,
    current_user: dict = Depends(require_parent)
):
    return get_enfant_evaluations(id_eleve, current_user)

# ================================================
# SECTION 5 : RAPPORTS
# ================================================

# -----------------------------------------------
# Recuperer le rapport mensuel d'un enfant
# -----------------------------------------------
@router.get("/enfant/{id_eleve}/rapports/{mois}/{annee}")
def route_get_rapport(
    id_eleve: int,
    mois: int,
    annee: int,
    current_user: dict = Depends(require_parent)
):
    return get_rapport_mensuel(id_eleve, mois, annee, current_user)

# ================================================
# SECTION 6 : PAIEMENTS
# ================================================

# -----------------------------------------------
# Recuperer les paiements du parent
# -----------------------------------------------
@router.get("/paiements")
def route_get_paiements(current_user: dict = Depends(require_parent)):
    return get_paiements(current_user)

# -----------------------------------------------
# Enregistrer un paiement
# -----------------------------------------------
@router.post("/paiements")
def route_create_paiement(
    data: PaiementCreate,
    current_user: dict = Depends(require_parent)
):
    return create_paiement(data, current_user)

# ================================================
# SECTION 7 : CONTRIBUTIONS
# ================================================

# -----------------------------------------------
# Recuperer les contributions du parent
# -----------------------------------------------
@router.get("/contributions")
def route_get_contributions(current_user: dict = Depends(require_parent)):
    return get_contributions(current_user)

# -----------------------------------------------
# Enregistrer une contribution
# -----------------------------------------------
@router.post("/contributions")
def route_create_contribution(
    data: ContributionCreate,
    current_user: dict = Depends(require_parent)
):
    return create_contribution(data, current_user)

# ================================================
# SECTION 8 : NOTIFICATIONS
# ================================================

# -----------------------------------------------
# Recuperer les notifications du parent
# -----------------------------------------------
@router.get("/notifications")
def route_get_notifications(current_user: dict = Depends(require_parent)):
    return get_notifications(current_user)

# -----------------------------------------------
# Marquer une notification comme lue
# -----------------------------------------------
@router.put("/notifications/{id_notification}/lue")
def route_marquer_lue(
    id_notification: int,
    current_user: dict = Depends(require_parent)
):
    return marquer_notification_lue(id_notification, current_user)

# -----------------------------------------------
# Marquer toutes les notifications comme lues
# -----------------------------------------------
@router.put("/notifications/toutes-lues")
def route_marquer_toutes_lues(current_user: dict = Depends(require_parent)):
    return marquer_toutes_notifications_lues(current_user)