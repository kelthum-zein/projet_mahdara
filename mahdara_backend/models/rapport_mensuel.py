# models/rapport_mensuel.py
# Modele representant la table rapports_mensuels dans Oracle

from database import get_connection

class RapportMensuel:

    # -----------------------------------------------
    # Recuperer tous les rapports d'un eleve
    # -----------------------------------------------
    @staticmethod
    def get_by_eleve(id_eleve: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_rapport, id_eleve, mois, annee,
                   taux_presence, hizb_debut_mois, thum_debut_mois,
                   hizb_fin_mois, thum_fin_mois,
                   nombre_thums_memorises, evaluations,
                   commentaire, date_creation
            FROM rapports_mensuels
            WHERE id_eleve = :id
            ORDER BY annee DESC, mois DESC
        """, {"id": id_eleve})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer un rapport par ID
    # -----------------------------------------------
    @staticmethod
    def get_by_id(id_rapport: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_rapport, id_eleve, mois, annee,
                   taux_presence, hizb_debut_mois, thum_debut_mois,
                   hizb_fin_mois, thum_fin_mois,
                   nombre_thums_memorises, evaluations,
                   commentaire, date_creation
            FROM rapports_mensuels
            WHERE id_rapport = :id
        """, {"id": id_rapport})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer un rapport par eleve, mois et annee
    # -----------------------------------------------
    @staticmethod
    def get_by_eleve_mois_annee(id_eleve: int, mois: int, annee: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_rapport, id_eleve, mois, annee,
                   taux_presence, hizb_debut_mois, thum_debut_mois,
                   hizb_fin_mois, thum_fin_mois,
                   nombre_thums_memorises, evaluations,
                   commentaire, date_creation
            FROM rapports_mensuels
            WHERE id_eleve = :id
            AND mois = :mois
            AND annee = :annee
        """, {"id": id_eleve, "mois": mois, "annee": annee})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer tous les rapports par enseignant
    # -----------------------------------------------
    @staticmethod
    def get_by_enseignant(id_enseignant: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT r.id_rapport, r.id_eleve, e.nom,
                   r.mois, r.annee, r.taux_presence,
                   r.hizb_debut_mois, r.thum_debut_mois,
                   r.hizb_fin_mois, r.thum_fin_mois,
                   r.nombre_thums_memorises, r.evaluations,
                   r.commentaire, r.date_creation
            FROM rapports_mensuels r
            JOIN eleves e ON r.id_eleve = e.id_eleve
            WHERE e.id_enseignant = :id
            ORDER BY r.annee DESC, r.mois DESC, e.nom
        """, {"id": id_enseignant})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer tous les rapports par mois et annee
    # -----------------------------------------------
    @staticmethod
    def get_by_mois_annee(mois: int, annee: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT r.id_rapport, r.id_eleve, e.nom,
                   r.mois, r.annee, r.taux_presence,
                   r.hizb_debut_mois, r.thum_debut_mois,
                   r.hizb_fin_mois, r.thum_fin_mois,
                   r.nombre_thums_memorises, r.evaluations,
                   r.commentaire, r.date_creation
            FROM rapports_mensuels r
            JOIN eleves e ON r.id_eleve = e.id_eleve
            WHERE r.mois = :mois
            AND r.annee = :annee
            ORDER BY e.nom
        """, {"mois": mois, "annee": annee})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Creer un rapport mensuel
    # -----------------------------------------------
    @staticmethod
    def create(id_eleve: int, mois: int, annee: int,
               taux_presence: float,
               hizb_debut_mois: int, thum_debut_mois: int,
               hizb_fin_mois: int, thum_fin_mois: int,
               nombre_thums_memorises: float,
               evaluations: str = None,
               commentaire: str = None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO rapports_mensuels
                (id_eleve, mois, annee, taux_presence,
                 hizb_debut_mois, thum_debut_mois,
                 hizb_fin_mois, thum_fin_mois,
                 nombre_thums_memorises, evaluations, commentaire)
            VALUES
                (:id_eleve, :mois, :annee, :taux_presence,
                 :hizb_debut_mois, :thum_debut_mois,
                 :hizb_fin_mois, :thum_fin_mois,
                 :nombre_thums_memorises, :evaluations, :commentaire)
        """, {
            "id_eleve": id_eleve,
            "mois": mois,
            "annee": annee,
            "taux_presence": taux_presence,
            "hizb_debut_mois": hizb_debut_mois,
            "thum_debut_mois": thum_debut_mois,
            "hizb_fin_mois": hizb_fin_mois,
            "thum_fin_mois": thum_fin_mois,
            "nombre_thums_memorises": nombre_thums_memorises,
            "evaluations": evaluations,
            "commentaire": commentaire
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Modifier un rapport mensuel existant
    # -----------------------------------------------
    @staticmethod
    def update(id_rapport: int, taux_presence: float,
               hizb_debut_mois: int, thum_debut_mois: int,
               hizb_fin_mois: int, thum_fin_mois: int,
               nombre_thums_memorises: float,
               evaluations: str = None,
               commentaire: str = None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE rapports_mensuels
            SET taux_presence = :taux_presence,
                hizb_debut_mois = :hizb_debut_mois,
                thum_debut_mois = :thum_debut_mois,
                hizb_fin_mois = :hizb_fin_mois,
                thum_fin_mois = :thum_fin_mois,
                nombre_thums_memorises = :nombre_thums_memorises,
                evaluations = :evaluations,
                commentaire = :commentaire
            WHERE id_rapport = :id
        """, {
            "taux_presence": taux_presence,
            "hizb_debut_mois": hizb_debut_mois,
            "thum_debut_mois": thum_debut_mois,
            "hizb_fin_mois": hizb_fin_mois,
            "thum_fin_mois": thum_fin_mois,
            "nombre_thums_memorises": nombre_thums_memorises,
            "evaluations": evaluations,
            "commentaire": commentaire,
            "id": id_rapport
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Supprimer un rapport mensuel
    # -----------------------------------------------
    @staticmethod
    def delete(id_rapport: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM rapports_mensuels
            WHERE id_rapport = :id
        """, {"id": id_rapport})
        connection.commit()
        cursor.close()
        connection.close()