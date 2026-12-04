# services/parent_service.py
# Logique metier pour les fonctionnalites du parent

from models.eleve import Eleve
from models.presence import Presence
from models.progression_journaliere import ProgressionJournaliere
from models.evaluation_hebdomadaire import EvaluationHebdomadaire
from models.rapport_mensuel import RapportMensuel
from models.paiement import Paiement
from models.contribution import Contribution
from models.notification import Notification
from fastapi import HTTPException

# ================================================
# SECTION 1 : VERIFICATION ENFANT
# ================================================

# -----------------------------------------------
# Verifier que l'enfant appartient au parent
# -----------------------------------------------
def verifier_enfant(id_eleve: int, current_user: dict):
    eleve = Eleve.get_by_id(id_eleve)
    if not eleve:
        raise HTTPException(status_code=404, detail="Elève non trouvé")
    if eleve[4] != current_user["id"]:
        raise HTTPException(status_code=403, detail="Accès non autorisé à cet élève")
    return eleve

# ================================================
# SECTION 2 : ENFANTS
# ================================================

# -----------------------------------------------
# Recuperer tous les enfants du parent
# -----------------------------------------------
def get_enfants(current_user: dict):
    enfants = Eleve.get_by_parent(current_user["id"])
    if not enfants:
        return []
    return [
        {
            "id_eleve": e[0],
            "nom": e[1],
            "date_naissance": str(e[2]) if e[2] else None,
            "niveau": e[3],
            "hizb_actuel": e[6],
            "thum_actuel": e[7],
            "progression_cible": e[8]
        }
        for e in enfants
    ]

# ================================================
# SECTION 3 : PROGRESSION
# ================================================

# -----------------------------------------------
# Recuperer la progression d'un enfant
# -----------------------------------------------
def get_enfant_progression(id_eleve: int, current_user: dict):
    verifier_enfant(id_eleve, current_user)
    progressions = ProgressionJournaliere.get_by_eleve(id_eleve)
    if not progressions:
        return []
    return [
        {
            "id_progression": p[0],
            "id_eleve": p[1],
            "date_progression": str(p[2]),
            "type_progression": p[3],
            "id_hizb_debut": p[4],
            "thum_debut": p[5],
            "id_hizb_fin": p[6],
            "thum_fin": p[7],
            "commentaire": p[8]
        }
        for p in progressions
    ]

# ================================================
# SECTION 4 : PRESENCES
# ================================================

# -----------------------------------------------
# Recuperer les presences d'un enfant
# -----------------------------------------------
def get_enfant_presences(id_eleve: int, current_user: dict):
    verifier_enfant(id_eleve, current_user)
    presences = Presence.get_by_eleve(id_eleve)
    if not presences:
        return []
    return [
        {
            "id_presence": p[0],
            "id_eleve": p[1],
            "date_presence": str(p[2]),
            "etat": p[3],
            "justification": p[4],
            "date_enregistrement": str(p[5]) if p[5] else None
        }
        for p in presences
    ]

# ================================================
# SECTION 5 : EVALUATIONS
# ================================================

# -----------------------------------------------
# Recuperer les evaluations d'un enfant
# -----------------------------------------------
def get_enfant_evaluations(id_eleve: int, current_user: dict):
    verifier_enfant(id_eleve, current_user)
    evaluations = EvaluationHebdomadaire.get_by_eleve(id_eleve)
    if not evaluations:
        return []
    return [
        {
            "id_evaluation": e[0],
            "id_eleve": e[1],
            "date_evaluation": str(e[2]),
            "id_hizb_evalue": e[3],
            "thum_debut_evalue": e[4],
            "thum_fin_evalue": e[5],
            "score": e[6],
            "commentaire": e[7]
        }
        for e in evaluations
    ]

# ================================================
# SECTION 6 : RAPPORTS
# ================================================

# -----------------------------------------------
# Recuperer le rapport mensuel d'un enfant
# -----------------------------------------------
def get_rapport_mensuel(id_eleve: int, mois: int, annee: int, current_user: dict):
    verifier_enfant(id_eleve, current_user)
    rapport = RapportMensuel.get_by_eleve_mois_annee(id_eleve, mois, annee)
    if not rapport:
        raise HTTPException(status_code=404, detail="Rapport mensuel non trouvé")
    return {
        "id_rapport": rapport[0],
        "id_eleve": rapport[1],
        "mois": rapport[2],
        "annee": rapport[3],
        "taux_presence": rapport[4],
        "hizb_debut_mois": rapport[5],
        "thum_debut_mois": rapport[6],
        "hizb_fin_mois": rapport[7],
        "thum_fin_mois": rapport[8],
        "nombre_thums_memorises": rapport[9],
        "evaluations": rapport[10],
        "commentaire": rapport[11],
        "date_creation": str(rapport[12]) if rapport[12] else None
    }

# ================================================
# SECTION 7 : PAIEMENTS
# ================================================

# -----------------------------------------------
# Recuperer les paiements du parent
# -----------------------------------------------
def get_paiements(current_user: dict):
    enfants = Eleve.get_by_parent(current_user["id"])
    if not enfants:
        return []
    tous_paiements = []
    for enfant in enfants:
        paiements = Paiement.get_by_eleve(enfant[0])
        for p in paiements:
            tous_paiements.append({
                "id_paiement": p[0],
                "id_eleve": p[1],
                "mois": p[2],
                "annee": p[3],
                "montant": p[4],
                "statut": p[5],
                "mode_paiement": p[6],
                "date_paiement": str(p[7]) if p[7] else None
            })
    return tous_paiements

# -----------------------------------------------
# Enregistrer un paiement
# -----------------------------------------------
def create_paiement(data, current_user: dict):
    # Verification que l'enfant appartient au parent
    verifier_enfant(data.id_eleve, current_user)

    # Verification si paiement existe deja pour ce mois
    paiement_existant = Paiement.get_by_eleve_mois_annee(
        data.id_eleve, data.mois, data.annee
    )
    if paiement_existant:
        raise HTTPException(
            status_code=400,
            detail="Un paiement existe déjà pour ce mois"
        )

    Paiement.create(
        id_eleve=data.id_eleve,
        mois=data.mois,
        annee=data.annee,
        montant=data.montant,
        statut="En attente",
        mode_paiement=data.mode_paiement,
        date_paiement=data.date_paiement
    )
    return {"message": "Paiement enregistré avec succès"}

# ================================================
# SECTION 8 : CONTRIBUTIONS
# ================================================

# -----------------------------------------------
# Recuperer les contributions du parent
# -----------------------------------------------
def get_contributions(current_user: dict):
    contributions = Contribution.get_by_utilisateur(current_user["id"])
    if not contributions:
        return []
    return [
        {
            "id_contribution": c[0],
            "type_don": c[3],
            "montant": c[4],
            "numero_transfert": c[5],
            "message_remerciement": c[6],
            "date_contribution": str(c[7]),
            "statut": c[8],
            "commentaire": c[9]
        }
        for c in contributions
    ]

# -----------------------------------------------
# Enregistrer une contribution
# -----------------------------------------------
def create_contribution(data, current_user: dict):
    # Verification montant positif
    if data.montant <= 0:
        raise HTTPException(
            status_code=400,
            detail="Le montant doit être supérieur à 0"
        )

    Contribution.create(
        id_utilisateur=current_user["id"],
        type_don=data.type_don,
        montant=data.montant,
        date_contribution=data.date_contribution,
        numero_transfert=data.numero_transfert,
        message_remerciement=data.message_remerciement,
        commentaire=data.commentaire
    )

    # Notification de confirmation au parent
    Notification.create(
        id_utilisateur=current_user["id"],
        titre="Contribution enregistrée",
        message=f"Votre contribution de {data.montant} a été enregistrée. Jazakom Allahu khayran.",
        type_notification="Parent"
    )

    return {"message": "Contribution enregistrée. Jazakom Allahu khayran 🤲"}

# ================================================
# SECTION 9 : NOTIFICATIONS
# ================================================

# -----------------------------------------------
# Recuperer les notifications du parent
# -----------------------------------------------
def get_notifications(current_user: dict):
    notifications = Notification.get_by_utilisateur(current_user["id"])
    if not notifications:
        return []
    return [
        {
            "id_notification": n[0],
            "titre": n[2],
            "message": n[3],
            "type": n[4],
            "lu": n[5],
            "date_creation": str(n[6]) if n[6] else None
        }
        for n in notifications
    ]

# -----------------------------------------------
# Marquer une notification comme lue
# -----------------------------------------------
def marquer_notification_lue(id_notification: int, current_user: dict):
    Notification.marquer_lue(id_notification)
    return {"message": "Notification marquée comme lue"}

# -----------------------------------------------
# Marquer toutes les notifications comme lues
# -----------------------------------------------
def marquer_toutes_notifications_lues(current_user: dict):
    Notification.marquer_toutes_lues(current_user["id"])
    return {"message": "Toutes les notifications marquées comme lues"}