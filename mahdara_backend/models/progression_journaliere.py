# models/progression_journaliere.py
# Modele representant la table progression_journaliere dans Oracle

from database import get_connection
from datetime import datetime

def _parse_date(date_str):
    if isinstance(date_str, str):
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    return date_str

class ProgressionJournaliere:

    # -----------------------------------------------
    # Recuperer toutes les progressions d'un eleve
    # -----------------------------------------------
    @staticmethod
    def get_by_eleve(id_eleve: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_progression, id_eleve, date_progression,
                   type_progression, id_hizb_debut, thum_debut,
                   id_hizb_fin, thum_fin, commentaire
            FROM progression_journaliere
            WHERE id_eleve = :id
            ORDER BY date_progression DESC
        """, {"id": id_eleve})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer la progression d'un eleve pour une date
    # -----------------------------------------------
    @staticmethod
    def get_by_eleve_et_date(id_eleve: int, date_progression):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_progression, id_eleve, date_progression,
                   type_progression, id_hizb_debut, thum_debut,
                   id_hizb_fin, thum_fin, commentaire
            FROM progression_journaliere
            WHERE id_eleve = :id
            AND date_progression = :date
            ORDER BY type_progression
        """, {"id": id_eleve, "date": date_progression})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer la derniere progression d'un eleve
    # -----------------------------------------------
    @staticmethod
    def get_derniere_by_eleve(id_eleve: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_progression, id_eleve, date_progression,
                   type_progression, id_hizb_debut, thum_debut,
                   id_hizb_fin, thum_fin, commentaire
            FROM progression_journaliere
            WHERE id_eleve = :id
            AND type_progression = 'nouveau'
            ORDER BY date_progression DESC
            FETCH FIRST 1 ROWS ONLY
        """, {"id": id_eleve})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer les progressions par enseignant et date
    # -----------------------------------------------
    @staticmethod
    def get_by_enseignant_et_date(id_enseignant: int, date_progression):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT pj.id_progression, pj.id_eleve, e.nom,
                   pj.date_progression, pj.type_progression,
                   pj.id_hizb_debut, pj.thum_debut,
                   pj.id_hizb_fin, pj.thum_fin, pj.commentaire
            FROM progression_journaliere pj
            JOIN eleves e ON pj.id_eleve = e.id_eleve
            WHERE e.id_enseignant = :id
            AND pj.date_progression = :date
            ORDER BY e.nom
        """, {"id": id_enseignant, "date": date_progression})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer les progressions d'un eleve par mois
    # -----------------------------------------------
    @staticmethod
    def get_by_eleve_et_mois(id_eleve: int, mois: int, annee: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_progression, id_eleve, date_progression,
                   type_progression, id_hizb_debut, thum_debut,
                   id_hizb_fin, thum_fin, commentaire
            FROM progression_journaliere
            WHERE id_eleve = :id
            AND EXTRACT(MONTH FROM date_progression) = :mois
            AND EXTRACT(YEAR FROM date_progression) = :annee
            ORDER BY date_progression
        """, {"id": id_eleve, "mois": mois, "annee": annee})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Enregistrer une progression
    # -----------------------------------------------
    @staticmethod
    def create(id_eleve: int, date_progression, type_progression: str,
               id_hizb_debut: int, thum_debut: int,
               id_hizb_fin: int, thum_fin: int,
               commentaire: str = None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO progression_journaliere
                (id_eleve, date_progression, type_progression,
                 id_hizb_debut, thum_debut,
                 id_hizb_fin, thum_fin, commentaire)
            VALUES
                (:id_eleve, :date_progression, :type_progression,
                 :id_hizb_debut, :thum_debut,
                 :id_hizb_fin, :thum_fin, :commentaire)
        """, {
            "id_eleve": id_eleve,
            "date_progression": _parse_date(date_progression),
            "type_progression": type_progression,
            "id_hizb_debut": id_hizb_debut,
            "thum_debut": thum_debut,
            "id_hizb_fin": id_hizb_fin,
            "thum_fin": thum_fin,
            "commentaire": commentaire
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Modifier une progression existante
    # -----------------------------------------------
    @staticmethod
    def update(id_progression: int, type_progression: str,
               id_hizb_debut: int, thum_debut: int,
               id_hizb_fin: int, thum_fin: int,
               commentaire: str = None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE progression_journaliere
            SET type_progression = :type_progression,
                id_hizb_debut = :id_hizb_debut,
                thum_debut = :thum_debut,
                id_hizb_fin = :id_hizb_fin,
                thum_fin = :thum_fin,
                commentaire = :commentaire
            WHERE id_progression = :id
        """, {
            "type_progression": type_progression,
            "id_hizb_debut": id_hizb_debut,
            "thum_debut": thum_debut,
            "id_hizb_fin": id_hizb_fin,
            "thum_fin": thum_fin,
            "commentaire": commentaire,
            "id": id_progression
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Supprimer une progression
    # -----------------------------------------------
    @staticmethod
    def delete(id_progression: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM progression_journaliere
            WHERE id_progression = :id
        """, {"id": id_progression})
        connection.commit()
        cursor.close()
        connection.close()


        @staticmethod
        def get_by_id(id_progression: int):
            connection = get_connection()
            cursor = connection.cursor()
            cursor.execute("""
            SELECT id_progression, id_eleve, date_progression,
               type_progression, id_hizb_debut, thum_debut,
               id_hizb_fin, thum_fin, commentaire
                FROM progression_journaliere
                WHERE id_progression = :id
                """, {"id": id_progression})
            row = cursor.fetchone()
            cursor.close()
            connection.close()
            return row 
        

