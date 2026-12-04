# routers/teacher_router.py
# Routes API pour les fonctionnalites de l'enseignant

from fastapi import APIRouter, Depends
from utils.dependencies import require_enseignant
from services.teacher_service import (
    get_eleves_enseignant,
    get_eleve_by_id,
    update_progression_cible,
    enregistrer_presence,
    modifier_presence,
    get_presences_par_date,
    get_presents_par_date,
    enregistrer_progression,
    modifier_progression,
    get_progressions_eleve,
    get_derniere_progression,
    enregistrer_evaluation,
    get_evaluations_eleve,
    get_rapport_mensuel,
    get_rapports_eleve,
    generer_rapport_mensuel,
    get_notifications,
    marquer_notification_lue,
    marquer_toutes_notifications_lues
)
from schemas.presence_schema import PresenceCreate, PresenceUpdate
from schemas.progression_schema import ProgressionCreate, ProgressionUpdate
from schemas.evaluation_schema import EvaluationCreate

router = APIRouter(prefix="/teacher", tags=["Teacher"])

# ================================================
# SECTION 1 : ELEVES
# ================================================

# -----------------------------------------------
# Recuperer tous les eleves de l'enseignant
# -----------------------------------------------
@router.get("/eleves")
def route_get_eleves(current_user: dict = Depends(require_enseignant)):
    return get_eleves_enseignant(current_user)

# -----------------------------------------------
# Recuperer un eleve par ID
# -----------------------------------------------
@router.get("/eleves/{id_eleve}")
def route_get_eleve(id_eleve: int, current_user: dict = Depends(require_enseignant)):
    return get_eleve_by_id(id_eleve, current_user)

# -----------------------------------------------
# Modifier la progression cible d'un eleve
# -----------------------------------------------
@router.put("/eleves/{id_eleve}/progression-cible")
def route_update_progression_cible(
    id_eleve: int,
    progression_cible: float,
    current_user: dict = Depends(require_enseignant)
):
    return update_progression_cible(id_eleve, progression_cible, current_user)

# ================================================
# SECTION 2 : PRESENCE
# ================================================

# -----------------------------------------------
# Enregistrer la presence d'un eleve
# -----------------------------------------------
@router.post("/presence")
def route_enregistrer_presence(
    data: PresenceCreate,
    current_user: dict = Depends(require_enseignant)
):
    return enregistrer_presence(data, current_user)

# -----------------------------------------------
# Modifier la presence d'un eleve
# -----------------------------------------------
@router.put("/presence/{id_presence}")
def route_modifier_presence(
    id_presence: int,
    data: PresenceUpdate,
    current_user: dict = Depends(require_enseignant)
):
    return modifier_presence(id_presence, data, current_user)

import traceback

# -----------------------------------------------
# Recuperer les presences par date
# -----------------------------------------------
@router.get("/presence")
def route_get_presences(
    date_presence: str,
    current_user: dict = Depends(require_enseignant)
):
    try:
        return get_presences_par_date(date_presence, current_user)
    except Exception as e:
        return {"error": str(e), "detail": traceback.format_exc()}

# -----------------------------------------------
# Recuperer les eleves presents par date
# -----------------------------------------------
@router.get("/presences/presents")
def route_get_presents(
    date_presence: str,
    current_user: dict = Depends(require_enseignant)
):
    return get_presents_par_date(date_presence, current_user)

# ================================================
# SECTION 3 : PROGRESSION
# ================================================

# -----------------------------------------------
# Enregistrer la progression journaliere
# -----------------------------------------------
@router.post("/progression")
def route_enregistrer_progression(
    data: ProgressionCreate,
    current_user: dict = Depends(require_enseignant)
):
    return enregistrer_progression(data, current_user)

# -----------------------------------------------
# Modifier une progression existante
# -----------------------------------------------
@router.put("/progression/{id_progression}")
def route_modifier_progression(
    id_progression: int,
    data: ProgressionUpdate,
    current_user: dict = Depends(require_enseignant)
):
    return modifier_progression(id_progression, data, current_user)

# -----------------------------------------------
# Recuperer les progressions d'un eleve
# -----------------------------------------------
@router.get("/progression/{id_eleve}")
def route_get_progressions(
    id_eleve: int,
    current_user: dict = Depends(require_enseignant)
):
    return get_progressions_eleve(id_eleve, current_user)

# -----------------------------------------------
# Recuperer la derniere progression d'un eleve
# -----------------------------------------------
@router.get("/progression/{id_eleve}/derniere")
def route_get_derniere_progression(
    id_eleve: int,
    current_user: dict = Depends(require_enseignant)
):
    return get_derniere_progression(id_eleve, current_user)

# ================================================
# SECTION 4 : EVALUATIONS
# ================================================

# -----------------------------------------------
# Enregistrer une evaluation hebdomadaire
# -----------------------------------------------
@router.post("/evaluations")
def route_enregistrer_evaluation(
    data: EvaluationCreate,
    current_user: dict = Depends(require_enseignant)
):
    return enregistrer_evaluation(data, current_user)

# -----------------------------------------------
# Recuperer les evaluations d'un eleve
# -----------------------------------------------
@router.get("/evaluations/{id_eleve}")
def route_get_evaluations(
    id_eleve: int,
    current_user: dict = Depends(require_enseignant)
):
    return get_evaluations_eleve(id_eleve, current_user)

# ================================================
# SECTION 5 : RAPPORTS MENSUELS
# ================================================

# -----------------------------------------------
# Recuperer tous les rapports d'un eleve
# -----------------------------------------------
@router.get("/rapports/{id_eleve}")
def route_get_rapports(
    id_eleve: int,
    current_user: dict = Depends(require_enseignant)
):
    return get_rapports_eleve(id_eleve, current_user)

# -----------------------------------------------
# Recuperer le rapport mensuel d'un eleve
# -----------------------------------------------
@router.get("/rapports/{id_eleve}/{mois}/{annee}")
def route_get_rapport_mensuel(
    id_eleve: int,
    mois: int,
    annee: int,
    current_user: dict = Depends(require_enseignant)
):
    return get_rapport_mensuel(id_eleve, mois, annee, current_user)

# -----------------------------------------------
# Generer un rapport mensuel automatiquement
# -----------------------------------------------
@router.post("/rapports/{id_eleve}/{mois}/{annee}/generer")
def route_generer_rapport(
    id_eleve: int,
    mois: int,
    annee: int,
    current_user: dict = Depends(require_enseignant)
):
    return generer_rapport_mensuel(id_eleve, mois, annee, current_user)

# ================================================
# SECTION 6 : NOTIFICATIONS
# ================================================

# -----------------------------------------------
# Recuperer les notifications de l'enseignant
# -----------------------------------------------
@router.get("/notifications")
def route_get_notifications(current_user: dict = Depends(require_enseignant)):
    return get_notifications(current_user)

# -----------------------------------------------
# Marquer une notification comme lue
# -----------------------------------------------
@router.put("/notifications/{id_notification}/lue")
def route_marquer_lue(
    id_notification: int,
    current_user: dict = Depends(require_enseignant)
):
    return marquer_notification_lue(id_notification, current_user)

# -----------------------------------------------
# Marquer toutes les notifications comme lues
# -----------------------------------------------
@router.put("/notifications/toutes-lues")
def route_marquer_toutes_lues(current_user: dict = Depends(require_enseignant)):
    return marquer_toutes_notifications_lues(current_user)