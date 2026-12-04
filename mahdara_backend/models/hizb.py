# models/hizb.py
# Modele representant la table hizbs dans Oracle

from database import get_connection

class Hizb:

    # -----------------------------------------------
    # Recuperer tous les hizbs
    # -----------------------------------------------
    @staticmethod
    def get_all():
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_hizb, numero_hizb, numero_juz
            FROM hizbs
            ORDER BY id_hizb
        """)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer un hizb par ID
    # -----------------------------------------------
    @staticmethod
    def get_by_id(id_hizb: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_hizb, numero_hizb, numero_juz
            FROM hizbs
            WHERE id_hizb = :id
        """, {"id": id_hizb})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer les hizbs d'un juz
    # -----------------------------------------------
    @staticmethod
    def get_by_juz(numero_juz: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_hizb, numero_hizb, numero_juz
            FROM hizbs
            WHERE numero_juz = :juz
            ORDER BY id_hizb
        """, {"juz": numero_juz})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows