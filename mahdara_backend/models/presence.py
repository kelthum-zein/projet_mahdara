# models/presence.py
from database import get_connection
from datetime import datetime

def _parse_date(date_str):
    if isinstance(date_str, str):
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    return date_str

class Presence:

    @staticmethod
    def get_by_eleve(id_eleve: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_presence, id_eleve, date_presence,
                   etat, justification, date_enregistrement
            FROM presence
            WHERE id_eleve = :eleve_id
            ORDER BY date_presence DESC
        """, {"eleve_id": id_eleve})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    @staticmethod
    def get_by_eleve_et_date(id_eleve: int, date_presence):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_presence, id_eleve, date_presence,
                   etat, justification, date_enregistrement
            FROM presence
            WHERE id_eleve = :eleve_id
            AND date_presence = :date_val
        """, {"eleve_id": id_eleve, "date_val": _parse_date(date_presence)})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    @staticmethod
    def get_by_date(date_presence):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT p.id_presence, p.id_eleve, e.nom,
                   p.date_presence, p.etat, p.justification
            FROM presence p
            JOIN eleves e ON p.id_eleve = e.id_eleve
            WHERE p.date_presence = :date_val
            ORDER BY e.nom
        """, {"date_val": _parse_date(date_presence)})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    @staticmethod
    def get_by_enseignant_et_date(id_enseignant: int, date_presence):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT p.id_presence, p.id_eleve, e.nom,
                   p.date_presence, p.etat, p.justification
            FROM presence p
            JOIN eleves e ON p.id_eleve = e.id_eleve
            WHERE e.id_enseignant = :ens_id
            AND p.date_presence = :date_val
            ORDER BY e.nom
        """, {"ens_id": id_enseignant, "date_val": _parse_date(date_presence)})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    @staticmethod
    def get_presents_by_enseignant_et_date(id_enseignant: int, date_presence):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT p.id_presence, p.id_eleve, e.nom,
                   p.date_presence, p.etat, p.justification
            FROM presence p
            JOIN eleves e ON p.id_eleve = e.id_eleve
            WHERE e.id_enseignant = :ens_id
            AND p.date_presence = :date_val
            AND p.etat = 'present'
            ORDER BY e.nom
        """, {"ens_id": id_enseignant, "date_val": _parse_date(date_presence)})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    @staticmethod
    def get_taux_by_eleve_et_mois(id_eleve: int, mois: int, annee: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT
                COUNT(*) AS total_jours,
                SUM(CASE WHEN etat = 'present' THEN 1 ELSE 0 END) AS jours_presents,
                ROUND(
                    SUM(CASE WHEN etat = 'present' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
                ) AS taux_presence
            FROM presence
            WHERE id_eleve = :eleve_id
            AND EXTRACT(MONTH FROM date_presence) = :mois_val
            AND EXTRACT(YEAR FROM date_presence) = :annee_val
        """, {"eleve_id": id_eleve, "mois_val": mois, "annee_val": annee})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    @staticmethod
    def create(id_eleve: int, date_presence, etat: str, justification: str = None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO presence (id_eleve, date_presence, etat, justification)
            VALUES (:eleve_id, :date_val, :etat_val, :just_val)
        """, {
            "eleve_id": id_eleve,
            "date_val": _parse_date(date_presence),
            "etat_val": etat,
            "just_val": justification
        })
        connection.commit()
        cursor.close()
        connection.close()

    @staticmethod
    def update(id_presence: int, etat: str, justification: str = None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE presence
            SET etat = :etat_val,
                justification = :just_val
            WHERE id_presence = :presence_id
        """, {
            "etat_val": etat,
            "just_val": justification,
            "presence_id": id_presence
        })
        connection.commit()
        cursor.close()
        connection.close()

    @staticmethod
    def delete(id_presence: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM presence
            WHERE id_presence = :presence_id
        """, {"presence_id": id_presence})
        connection.commit()
        cursor.close()
        connection.close()

    @staticmethod
    def get_by_id(id_presence: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_presence, id_eleve, date_presence,
                   etat, justification, date_enregistrement
            FROM presence
            WHERE id_presence = :presence_id
        """, {"presence_id": id_presence})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row