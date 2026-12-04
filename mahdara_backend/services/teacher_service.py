# services/teacher_service.py
# Logique metier pour les fonctionnalites de l'enseignant

from models.eleve import Eleve
from models.presence import Presence
from models.progression_journaliere import ProgressionJournaliere
from models.evaluation_hebdomadaire import EvaluationHebdomadaire
from models.rapport_mensuel import RapportMensuel
from models.notification import Notification
from fastapi import HTTPException

# ================================================
# SECTION 1 : GESTION DES ELEVES
# ================================================

# -----------------------------------------------
# Recuperer les eleves de l'enseignant connecte
# -----------------------------------------------
def get_eleves_enseignant(current_user: dict):
    id_utilisateur = current_user["id"]
    eleves = Eleve.get_by_enseignant_ou_delegue(id_utilisateur)
    if not eleves:
        return []
    return [
        {
            "id_eleve": e[0],
            "nom": e[1],
            "date_naissance": str(e[2]) if e[2] else None,
            "niveau": e[3],
            "id_parent": e[4],
            "id_enseignant": e[5],
            "hizb_actuel": e[6],
            "thum_actuel": e[7],
            "progression_cible": e[8]
        }
        for e in eleves
    ]

# -----------------------------------------------
# Recuperer un eleve par ID
# -----------------------------------------------
def get_eleve_by_id(id_eleve: int, current_user: dict):
    eleve = Eleve.get_by_id(id_eleve)
    if not eleve:
        raise HTTPException(status_code=404, detail="Eleve non trouvé")

    # Verification que l'eleve appartient a l'enseignant ou son delegue
    eleves_autorises = Eleve.get_by_enseignant_ou_delegue(current_user["id"])
    ids_autorises = [e[0] for e in eleves_autorises]
    if id_eleve not in ids_autorises:
        raise HTTPException(status_code=403, detail="Accès non autorisé à cet élève")

    return {
        "id_eleve": eleve[0],
        "nom": eleve[1],
        "date_naissance": str(eleve[2]) if eleve[2] else None,
        "niveau": eleve[3],
        "id_parent": eleve[4],
        "id_enseignant": eleve[5],
        "hizb_actuel": eleve[6],
        "thum_actuel": eleve[7],
        "progression_cible": eleve[8]
    }

# -----------------------------------------------
# Modifier la progression cible d'un eleve
# -----------------------------------------------
def update_progression_cible(id_eleve: int, progression_cible: float, current_user: dict):
    # Verification que la valeur est valide
    if progression_cible not in [0.5, 1, 2]:
        raise HTTPException(
            status_code=400,
            detail="progression_cible doit être 0.5, 1 ou 2"
        )

    # Verification que l'eleve appartient a l'enseignant
    eleve = get_eleve_by_id(id_eleve, current_user)

    Eleve.update_progression_cible(id_eleve, progression_cible)

    # Notification au parent
    if eleve["id_parent"]:
        Notification.create(
            id_utilisateur=eleve["id_parent"],
            titre="Modification du niveau de mémorisation",
            message=f"La progression journalière de {eleve['nom']} a été modifiée à {progression_cible} thum(s) par jour.",
            type_notification="Parent"
        )

    return {"message": "Progression cible mise à jour avec succès"}

# ================================================
# SECTION 2 : GESTION DE LA PRESENCE
# ================================================

# -----------------------------------------------
# Enregistrer la presence d'un eleve
# -----------------------------------------------
def enregistrer_presence(data, current_user: dict):
    # Verification que l'eleve appartient a l'enseignant
    eleve = get_eleve_by_id(data.id_eleve, current_user)

    # Verification si la presence existe deja
    presence_existante = Presence.get_by_eleve_et_date(
        data.id_eleve, data.date_presence
    )
    if presence_existante:
        raise HTTPException(
            status_code=400,
            detail="La présence de cet élève est déjà enregistrée pour cette date"
        )

    # Verification de la valeur etat
    if data.etat not in ["present", "absent"]:
        raise HTTPException(
            status_code=400,
            detail="L'état doit être 'present' ou 'absent'"
        )

    Presence.create(
        id_eleve=data.id_eleve,
        date_presence=data.date_presence,
        etat=data.etat
    )

    # Notification au parent
    if eleve["id_parent"]:
        if data.etat == "present":
            message = f"Votre enfant {eleve['nom']} était présent aujourd'hui."
        else:
            message = f"Votre enfant {eleve['nom']} était absent aujourd'hui."

        Notification.create(
            id_utilisateur=eleve["id_parent"],
            titre="Présence enregistrée",
            message=message,
            type_notification="Parent"
        )

    return {"message": "Présence enregistrée avec succès"}

# -----------------------------------------------
# Modifier la presence d'un eleve
# -----------------------------------------------
def modifier_presence(id_presence: int, data, current_user: dict):
    # Verification que la presence existe
    presence = Presence.get_by_id(id_presence)
    if not presence:
        raise HTTPException(status_code=404, detail="Présence non trouvée")

    # Verification que l'eleve appartient a l'enseignant
    get_eleve_by_id(presence[1], current_user)

    Presence.update(
        id_presence=id_presence,
        etat=data.etat if data.etat else presence[3],
        justification=data.justification
    )
    return {"message": "Présence modifiée avec succès"}

# -----------------------------------------------
# Recuperer les presences par enseignant et date
# -----------------------------------------------
def get_presences_par_date(date_presence: str, current_user: dict):
    id_utilisateur = current_user["id"]
    presences = Presence.get_by_enseignant_et_date(id_utilisateur, date_presence)
    if not presences:
        return []
    return [
        {
            "id_presence": p[0],
            "id_eleve": p[1],
            "nom": p[2],
            "date_presence": str(p[3]),
            "etat": p[4],
            "justification": p[5]
        }
        for p in presences
    ]

# -----------------------------------------------
# Recuperer les eleves presents par enseignant et date
# -----------------------------------------------
def get_presents_par_date(date_presence: str, current_user: dict):
    id_utilisateur = current_user["id"]
    presents = Presence.get_presents_by_enseignant_et_date(id_utilisateur, date_presence)
    if not presents:
        return []
    return [
        {
            "id_presence": p[0],
            "id_eleve": p[1],
            "nom": p[2],
            "date_presence": str(p[3]),
            "etat": p[4],
            "justification": p[5]
        }
        for p in presents
    ]

# ================================================
# SECTION 3 : GESTION DE LA PROGRESSION
# ================================================

# -----------------------------------------------
# Enregistrer la progression journaliere d'un eleve
# -----------------------------------------------
def enregistrer_progression(data, current_user: dict):
    # Verification que l'eleve appartient a l'enseignant
    eleve = get_eleve_by_id(data.id_eleve, current_user)

    # Verification que l'eleve est present ce jour
    presence = Presence.get_by_eleve_et_date(data.id_eleve, data.date_progression)
    if not presence:
        raise HTTPException(
            status_code=400,
            detail="Impossible d'enregistrer la progression : présence non enregistrée"
        )
    if presence[3] == "absent":
        raise HTTPException(
            status_code=400,
            detail="Impossible d'enregistrer la progression : l'élève est absent"
        )

    # Verification du type_progression
    if data.type_progression not in ["nouveau", "revision"]:
        raise HTTPException(
            status_code=400,
            detail="type_progression doit être 'nouveau' ou 'revision'"
        )

    ProgressionJournaliere.create(
        id_eleve=data.id_eleve,
        date_progression=data.date_progression,
        type_progression=data.type_progression,
        id_hizb_debut=data.id_hizb_debut,
        thum_debut=data.thum_debut,
        id_hizb_fin=data.id_hizb_fin,
        thum_fin=data.thum_fin,
        commentaire=data.commentaire
    )

    # Mise a jour de la position actuelle si type = nouveau
    if data.type_progression == "nouveau":
        Eleve.update_position(
            id_eleve=data.id_eleve,
            hizb_actuel=data.id_hizb_fin,
            thum_actuel=data.thum_fin
        )

    # Notification au parent
    if eleve["id_parent"]:
        Notification.create(
            id_utilisateur=eleve["id_parent"],
            titre="Progression enregistrée",
            message=f"{eleve['nom']} a {'mémorisé' if data.type_progression == 'nouveau' else 'révisé'} du hizb {data.id_hizb_debut} thum {data.thum_debut} au hizb {data.id_hizb_fin} thum {data.thum_fin}.",
            type_notification="Parent"
        )

    return {"message": "Progression enregistrée avec succès"}

# -----------------------------------------------
# Modifier une progression existante
# -----------------------------------------------
def modifier_progression(id_progression: int, data, current_user: dict):
    # Verification que la progression existe
    progression = ProgressionJournaliere.get_by_id(id_progression)
    if not progression:
        raise HTTPException(status_code=404, detail="Progression non trouvée")

    # Verification que l'eleve appartient a l'enseignant
    get_eleve_by_id(progression[1], current_user)

    ProgressionJournaliere.update(
        id_progression=id_progression,
        type_progression=data.type_progression if data.type_progression else progression[3],
        id_hizb_debut=progression[4],
        thum_debut=progression[5],
        id_hizb_fin=data.id_hizb_fin if data.id_hizb_fin else progression[6],
        thum_fin=data.thum_fin if data.thum_fin else progression[7],
        commentaire=data.commentaire if data.commentaire else progression[8]
    )
    return {"message": "Progression modifiée avec succès"}

# -----------------------------------------------
# Recuperer les progressions d'un eleve
# -----------------------------------------------
def get_progressions_eleve(id_eleve: int, current_user: dict):
    get_eleve_by_id(id_eleve, current_user)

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

# -----------------------------------------------
# Recuperer la derniere progression d'un eleve
# -----------------------------------------------
def get_derniere_progression(id_eleve: int, current_user: dict):
    get_eleve_by_id(id_eleve, current_user)

    progression = ProgressionJournaliere.get_derniere_by_eleve(id_eleve)
    if not progression:
        raise HTTPException(status_code=404, detail="Aucune progression trouvée")
    return {
        "id_progression": progression[0],
        "id_eleve": progression[1],
        "date_progression": str(progression[2]),
        "type_progression": progression[3],
        "id_hizb_debut": progression[4],
        "thum_debut": progression[5],
        "id_hizb_fin": progression[6],
        "thum_fin": progression[7],
        "commentaire": progression[8]
    }

# ================================================
# SECTION 4 : GESTION DES EVALUATIONS
# ================================================

# -----------------------------------------------
# Enregistrer une evaluation hebdomadaire
# -----------------------------------------------
def enregistrer_evaluation(data, current_user: dict):
    # Verification que l'eleve appartient a l'enseignant
    eleve = get_eleve_by_id(data.id_eleve, current_user)

    # Verification du score
    scores_valides = ["Excellent", "Très bon", "Bon", "Passable", "Faible"]
    if data.score not in scores_valides:
        raise HTTPException(
            status_code=400,
            detail=f"Score invalide. Valeurs acceptées : {scores_valides}"
        )

    EvaluationHebdomadaire.create(
        id_eleve=data.id_eleve,
        date_evaluation=data.date_evaluation,
        id_hizb_evalue=data.id_hizb_evalue,
        thum_debut_evalue=data.thum_debut_evalue,
        thum_fin_evalue=data.thum_fin_evalue,
        score=data.score,
        commentaire=data.commentaire
    )

    # Notification au parent
    if eleve["id_parent"]:
        Notification.create(
            id_utilisateur=eleve["id_parent"],
            titre="Résultat de l'évaluation hebdomadaire",
            message=f"{eleve['nom']} a obtenu la note : {data.score} lors de l'évaluation hebdomadaire.",
            type_notification="Parent"
        )

    return {"message": "Evaluation enregistrée avec succès"}

# -----------------------------------------------
# Recuperer les evaluations d'un eleve
# -----------------------------------------------
def get_evaluations_eleve(id_eleve: int, current_user: dict):
    get_eleve_by_id(id_eleve, current_user)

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
# SECTION 5 : RAPPORTS MENSUELS
# ================================================

# -----------------------------------------------
# Recuperer le rapport mensuel d'un eleve
# -----------------------------------------------
def get_rapport_mensuel(id_eleve: int, mois: int, annee: int, current_user: dict):
    get_eleve_by_id(id_eleve, current_user)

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

# ------------------------------------------------
# Recuperer tous les rapports d'un eleve
# ------------------------------------------------
def get_rapports_eleve(id_eleve: int, current_user: dict):
    get_eleve_by_id(id_eleve, current_user)

    rapports = RapportMensuel.get_by_eleve(id_eleve)
    if not rapports:
        return []
    return [
        {
            "id_rapport": r[0],
            "id_eleve": r[1],
            "mois": r[2],
            "annee": r[3],
            "taux_presence": r[4],
            "hizb_debut_mois": r[5],
            "thum_debut_mois": r[6],
            "hizb_fin_mois": r[7],
            "thum_fin_mois": r[8],
            "nombre_thums_memorises": r[9],
            "evaluations": r[10],
            "commentaire": r[11],
            "date_creation": str(r[12]) if r[12] else None
        }
        for r in rapports
    ]

# ------------------------------------------------
# Generer un rapport mensuel automatiquement
# ------------------------------------------------
def generer_rapport_mensuel(id_eleve: int, mois: int, annee: int, current_user: dict):
    # Verification que l'eleve appartient a l'enseignant
    eleve = get_eleve_by_id(id_eleve, current_user)
    
    # Verifier si le rapport existe deja
    rapport_existant = RapportMensuel.get_by_eleve_mois_annee(id_eleve, mois, annee)
    if rapport_existant:
        raise HTTPException(
            status_code=400,
            detail="Un rapport existe déjà pour ce mois"
        )
    
    # Calculer le taux de presence
    taux_presence_data = Presence.get_taux_by_eleve_et_mois(id_eleve, mois, annee)
    taux_presence = taux_presence_data[2] if taux_presence_data and taux_presence_data[2] else 0.0
    
    # Recuperer les progressions du mois
    progressions = ProgressionJournaliere.get_by_eleve_et_mois(id_eleve, mois, annee)
    
    # Calculer hizb debut et fin du mois
    if progressions:
        # Premier jour du mois
        premiere_progression = progressions[0]
        hizb_debut_mois = premiere_progression[4]  # id_hizb_debut
        thum_debut_mois = premiere_progression[5]  # thum_debut
        
        # Dernier jour du mois
        derniere_progression = progressions[-1]
        hizb_fin_mois = derniere_progression[6]  # id_hizb_fin
        thum_fin_mois = derniere_progression[7]  # thum_fin
        
        # Calculer nombre de thums memorises (seulement type nouveau)
        nombre_thums = 0
        for p in progressions:
            if p[3] == 'nouveau':  # type_progression
                # Calculer la difference entre debut et fin
                hizb_debut = p[4]
                thum_debut = p[5]
                hizb_fin = p[6]
                thum_fin = p[7]
                
                # Conversion en thums totaux
                thums_debut_total = (hizb_debut - 1) * 8 + thum_debut
                thums_fin_total = (hizb_fin - 1) * 8 + thum_fin
                nombre_thums += (thums_fin_total - thums_debut_total)
    else:
        # Pas de progression ce mois
        hizb_debut_mois = eleve["hizb_actuel"]
        thum_debut_mois = eleve["thum_actuel"]
        hizb_fin_mois = eleve["hizb_actuel"]
        thum_fin_mois = eleve["thum_actuel"]
        nombre_thums = 0
    
    # Recuperer les evaluations du mois
    evaluations_data = EvaluationHebdomadaire.get_by_eleve_et_mois(id_eleve, mois, annee)
    evaluations_text = ""
    if evaluations_data:
        scores = [e[6] for e in evaluations_data]  # score
        evaluations_text = ", ".join(scores)
    
    # Creer le rapport
    RapportMensuel.create(
        id_eleve=id_eleve,
        mois=mois,
        annee=annee,
        taux_presence=taux_presence,
        hizb_debut_mois=hizb_debut_mois,
        thum_debut_mois=thum_debut_mois,
        hizb_fin_mois=hizb_fin_mois,
        thum_fin_mois=thum_fin_mois,
        nombre_thums_memorises=nombre_thums,
        evaluations=evaluations_text if evaluations_text else None,
        commentaire=f"Rapport généré automatiquement pour {eleve['nom']}"
    )
    
    # Notification au parent
    if eleve["id_parent"]:
        Notification.create(
            id_utilisateur=eleve["id_parent"],
            titre="Rapport mensuel disponible",
            message=f"Le rapport mensuel de {eleve['nom']} pour {mois}/{annee} est maintenant disponible.",
            type_notification="Parent"
        )
    
    return {"message": "Rapport mensuel généré avec succès"}

# ================================================
# SECTION 6 : NOTIFICATIONS
# ================================================

# -----------------------------------------------
# Recuperer les notifications de l'enseignant
# -----------------------------------------------
def get_notifications(current_user: dict):
    id_utilisateur = current_user["id"]
    notifications = Notification.get_by_utilisateur(id_utilisateur)
    if not notifications:
        return []
    return [
        {
            "id_notification": n[0],
            "id_utilisateur": n[1],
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