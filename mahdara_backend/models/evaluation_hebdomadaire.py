# models/evaluation_hebdomadaire.py
# Modele representant la table evaluations_hebdomadaires dans Oracle

from database import get_connection

class EvaluationHebdomadaire:

    # -----------------------------------------------
    # Recuperer toutes les evaluations d'un eleve
    # -----------------------------------------------
    @staticmethod
    def get_by_eleve(id_eleve: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_evaluation, id_eleve, date_evaluation,
                   id_hizb_evalue, thum_debut_evalue, thum_fin_evalue,
                   score, commentaire
            FROM evaluations_hebdomadaires
            WHERE id_eleve = :id
            ORDER BY date_evaluation DESC
        """, {"id": id_eleve})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer une evaluation par ID
    # -----------------------------------------------
    @staticmethod
    def get_by_id(id_evaluation: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_evaluation, id_eleve, date_evaluation,
                   id_hizb_evalue, thum_debut_evalue, thum_fin_evalue,
                   score, commentaire
            FROM evaluations_hebdomadaires
            WHERE id_evaluation = :id
        """, {"id": id_evaluation})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer les evaluations par enseignant
    # -----------------------------------------------
    @staticmethod
    def get_by_enseignant(id_enseignant: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT ev.id_evaluation, ev.id_eleve, e.nom,
                   ev.date_evaluation, ev.id_hizb_evalue,
                   ev.thum_debut_evalue, ev.thum_fin_evalue,
                   ev.score, ev.commentaire
            FROM evaluations_hebdomadaires ev
            JOIN eleves e ON ev.id_eleve = e.id_eleve
            WHERE e.id_enseignant = :id
            ORDER BY ev.date_evaluation DESC
        """, {"id": id_enseignant})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer les evaluations d'un eleve par mois
    # -----------------------------------------------
    @staticmethod
    def get_by_eleve_et_mois(id_eleve: int, mois: int, annee: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_evaluation, id_eleve, date_evaluation,
                   id_hizb_evalue, thum_debut_evalue, thum_fin_evalue,
                   score, commentaire
            FROM evaluations_hebdomadaires
            WHERE id_eleve = :id
            AND EXTRACT(MONTH FROM date_evaluation) = :mois
            AND EXTRACT(YEAR FROM date_evaluation) = :annee
            ORDER BY date_evaluation
        """, {"id": id_eleve, "mois": mois, "annee": annee})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Enregistrer une evaluation
    # -----------------------------------------------
    @staticmethod
    def create(id_eleve: int, date_evaluation,
               id_hizb_evalue: int, thum_debut_evalue: int,
               thum_fin_evalue: int, score: str,
               commentaire: str = None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO evaluations_hebdomadaires
                (id_eleve, date_evaluation, id_hizb_evalue,
                 thum_debut_evalue, thum_fin_evalue, score, commentaire)
            VALUES
                (:id_eleve, TO_DATE(:date_evaluation, 'YYYY-MM-DD'), :id_hizb_evalue,
                 :thum_debut_evalue, :thum_fin_evalue, :score, :commentaire)
        """, {
            "id_eleve": id_eleve,
            "date_evaluation": date_evaluation,
            "id_hizb_evalue": id_hizb_evalue,
            "thum_debut_evalue": thum_debut_evalue,
            "thum_fin_evalue": thum_fin_evalue,
            "score": score,
            "commentaire": commentaire
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Modifier une evaluation existante
    # -----------------------------------------------
    @staticmethod
    def update(id_evaluation: int, id_hizb_evalue: int,
               thum_debut_evalue: int, thum_fin_evalue: int,
               score: str, commentaire: str = None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE evaluations_hebdomadaires
            SET id_hizb_evalue = :id_hizb_evalue,
                thum_debut_evalue = :thum_debut_evalue,
                thum_fin_evalue = :thum_fin_evalue,
                score = :score,
                commentaire = :commentaire
            WHERE id_evaluation = :id
        """, {
            "id_hizb_evalue": id_hizb_evalue,
            "thum_debut_evalue": thum_debut_evalue,
            "thum_fin_evalue": thum_fin_evalue,
            "score": score,
            "commentaire": commentaire,
            "id": id_evaluation
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Supprimer une evaluation
    # -----------------------------------------------
    @staticmethod
    def delete(id_evaluation: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM evaluations_hebdomadaires
            WHERE id_evaluation = :id
        """, {"id": id_evaluation})
        connection.commit()
        cursor.close()
        connection.close()