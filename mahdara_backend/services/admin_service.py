from database import get_connection
from utils.auth_utils import hash_password

# -----------------------------------------------
# ELEVES
# -----------------------------------------------

def get_all_eleves():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id_eleve, nom, niveau, hizb_actuel, thum_actuel FROM eleves")
    rows = cursor.fetchall()
    conn.close()
    return [{"id_eleve": r[0], "nom": r[1], "niveau": r[2],
             "hizb_actuel": r[3], "thum_actuel": r[4]} for r in rows]

def add_eleve(data):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO eleves (nom, niveau, id_parent, id_enseignant, hizb_actuel, thum_actuel, progression_cible)
        VALUES (:nom, :niveau, :id_parent, :id_enseignant, :hizb_actuel, :thum_actuel, :progression_cible)
    """, {
        "nom": data.nom,
        "niveau": data.niveau,
        "id_parent": data.id_parent,
        "id_enseignant": data.id_enseignant,
        "hizb_actuel": data.hizb_actuel,
        "thum_actuel": data.thum_actuel,
        "progression_cible": data.progression_cible
    })
    conn.commit()
    conn.close()
    return {"message": "Eleve ajoute avec succes"}

def update_eleve(id_eleve, data):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE eleves SET nom=:nom, niveau=:niveau
        WHERE id_eleve=:id_eleve
    """, {"nom": data.nom, "niveau": data.niveau, "id_eleve": id_eleve})
    conn.commit()
    conn.close()
    return {"message": "Eleve modifie avec succes"}

def delete_eleve(id_eleve):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM eleves WHERE id_eleve=:id", {"id": id_eleve})
    conn.commit()
    conn.close()
    return {"message": "Eleve supprime avec succes"}

# -----------------------------------------------
# ENSEIGNANTS
# -----------------------------------------------

def get_all_enseignants():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id_utilisateur, nom, email FROM utilisateurs WHERE role='enseignant'")
    rows = cursor.fetchall()
    conn.close()
    return [{"id": r[0], "nom": r[1], "email": r[2]} for r in rows]

def add_enseignant(data):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO utilisateurs (nom, email, mot_de_passe, role)
        VALUES (:nom, :email, :mot_de_passe, 'enseignant')
    """, {
        "nom": data.nom,
        "email": data.email,
        "mot_de_passe": hash_password(data.mot_de_passe)
    })
    conn.commit()
    conn.close()
    return {"message": "Enseignant ajoute avec succes"}

def delete_enseignant(id_enseignant):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM utilisateurs WHERE id_utilisateur=:id", {"id": id_enseignant})
    conn.commit()
    conn.close()
    return {"message": "Enseignant supprime avec succes"}

# -----------------------------------------------
# PAIEMENTS
# -----------------------------------------------

def get_all_paiements():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id_paiement, id_eleve, montant, statut, date_paiement FROM paiements")
    rows = cursor.fetchall()
    conn.close()
    return [{"id_paiement": r[0], "id_eleve": r[1],
             "montant": r[2], "statut": r[3], "date_paiement": str(r[4])} for r in rows]

# -----------------------------------------------
# DASHBOARD
# -----------------------------------------------

def get_dashboard():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM eleves")
    total_eleves = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM utilisateurs WHERE role='enseignant'")
    total_enseignants = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM paiements WHERE statut='Payé'")
    total_paiements = cursor.fetchone()[0]
    conn.close()
    return {
        "total_eleves": total_eleves,
        "total_enseignants": total_enseignants,
        "total_paiements": total_paiements
    }

# -----------------------------------------------
# PAIEMENTS — AJOUT
# -----------------------------------------------
def add_paiement(data):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO paiements (id_eleve, mois, annee, montant, statut, mode_paiement, date_paiement)
        VALUES (:id_eleve, :mois, :annee, :montant, :statut, :mode_paiement, TO_DATE(:date_paiement, 'YYYY-MM-DD'))
    """, {
        "id_eleve": data.id_eleve,
        "mois": data.mois,
        "annee": data.annee,
        "montant": data.montant,
        "statut": data.statut,
        "mode_paiement": data.mode_paiement,
        "date_paiement": data.date_paiement
    })
    conn.commit()
    conn.close()
    return {"message": "Paiement ajoute avec succes"}

# -----------------------------------------------
# NOTIFICATIONS — ENVOI
# -----------------------------------------------
def send_notification(data):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO notifications (id_utilisateur, titre, message, type)
        VALUES (:id_utilisateur, :titre, :message, :type)
    """, {
        "id_utilisateur": data.id_destinataire,
        "titre": data.titre,
        "message": data.message,
        "type": data.type_notification
    })
    conn.commit()
    conn.close()
    return {"message": "Notification envoyee avec succes"}

# -----------------------------------------------
# DELEGATION — AJOUT
# -----------------------------------------------
def add_delegation(data):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO delegation_enseignant 
        (id_enseignant_principal, id_enseignant_delegue, date_debut, date_fin, actif)
        VALUES (:id_principal, :id_delegue, 
        TO_DATE(:date_debut, 'YYYY-MM-DD'), 
        TO_DATE(:date_fin, 'YYYY-MM-DD'), :actif)
    """, {
        "id_principal": data.id_enseignant_principal,
        "id_delegue": data.id_enseignant_delegue,
        "date_debut": data.date_debut,
        "date_fin": data.date_fin,
        "actif": data.actif
    })
    conn.commit()
    conn.close()
    return {"message": "Delegation ajoutee avec succes"}

# -----------------------------------------------
# CONTRIBUTIONS
# -----------------------------------------------
def get_all_contributions():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id_contribution, id_utilisateur, type_don, montant, statut FROM contributions")
    rows = cursor.fetchall()
    conn.close()
    return [{"id_contribution": r[0], "id_utilisateur": r[1],
             "type_don": r[2], "montant": r[3], "statut": r[4]} for r in rows]

def confirmer_contribution(id_contribution):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE contributions SET statut='Confirme'
        WHERE id_contribution=:id
    """, {"id": id_contribution})
    conn.commit()
    conn.close()
    return {"message": "Contribution confirmee"}

# -----------------------------------------------
# RAPPORTS
# -----------------------------------------------
def get_all_rapports():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id_rapport, id_eleve, mois, annee FROM rapports_mensuels")
    rows = cursor.fetchall()
    conn.close()
    return [{"id_rapport": r[0], "id_eleve": r[1],
             "mois": r[2], "annee": r[3]} for r in rows]

# -----------------------------------------------
# ENSEIGNANTS — MODIFIER
# -----------------------------------------------
def update_enseignant(id_enseignant, data):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE utilisateurs SET nom=:nom, email=:email
        WHERE id_utilisateur=:id
    """, {"nom": data.nom, "email": data.email, "id": id_enseignant})
    conn.commit()
    conn.close()
    return {"message": "Enseignant modifie avec succes"}


# -----------------------------------------------
# PARENTS — liste pour le formulaire d'ajout élève
# -----------------------------------------------

def get_all_parents():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id_utilisateur, nom, email FROM utilisateurs WHERE role='parent'"
    )
    rows = cursor.fetchall()
    conn.close()
    return [{"id": r[0], "nom": r[1], "email": r[2]} for r in rows]