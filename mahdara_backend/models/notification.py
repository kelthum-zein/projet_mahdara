# models/notification.py
# Modele representant la table notifications dans Oracle

from database import get_connection

class Notification:

    # -----------------------------------------------
    # Recuperer toutes les notifications d'un utilisateur
    # -----------------------------------------------
    @staticmethod
    def get_by_utilisateur(id_utilisateur: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_notification, id_utilisateur, titre,
                   message, type, lu, date_creation
            FROM notifications
            WHERE id_utilisateur = :id
            ORDER BY date_creation DESC
        """, {"id": id_utilisateur})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer les notifications non lues d'un utilisateur
    # -----------------------------------------------
    @staticmethod
    def get_non_lues_by_utilisateur(id_utilisateur: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_notification, id_utilisateur, titre,
                   message, type, lu, date_creation
            FROM notifications
            WHERE id_utilisateur = :id
            AND lu = 0
            ORDER BY date_creation DESC
        """, {"id": id_utilisateur})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer une notification par ID
    # -----------------------------------------------
    @staticmethod
    def get_by_id(id_notification: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_notification, id_utilisateur, titre,
                   message, type, lu, date_creation
            FROM notifications
            WHERE id_notification = :id
        """, {"id": id_notification})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Compter les notifications non lues d'un utilisateur
    # -----------------------------------------------
    @staticmethod
    def count_non_lues(id_utilisateur: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT COUNT(*)
            FROM notifications
            WHERE id_utilisateur = :id
            AND lu = 0
        """, {"id": id_utilisateur})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row[0] if row[0] else 0

    # -----------------------------------------------
    # Envoyer une notification a un utilisateur
    # -----------------------------------------------
    @staticmethod
    def create(id_utilisateur: int, titre: str,
               message: str, type_notification: str = 'Systeme'):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO notifications
                (id_utilisateur, titre, message, type)
            VALUES
                (:id_utilisateur, :titre, :message, :type)
        """, {
            "id_utilisateur": id_utilisateur,
            "titre": titre,
            "message": message,
            "type": type_notification
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Envoyer une notification a plusieurs utilisateurs
    # -----------------------------------------------
    @staticmethod
    def create_pour_plusieurs(ids_utilisateurs: list, titre: str,
                               message: str, type_notification: str = 'Systeme'):
        connection = get_connection()
        cursor = connection.cursor()
        for id_utilisateur in ids_utilisateurs:
            cursor.execute("""
                INSERT INTO notifications
                    (id_utilisateur, titre, message, type)
                VALUES
                    (:id_utilisateur, :titre, :message, :type)
            """, {
                "id_utilisateur": id_utilisateur,
                "titre": titre,
                "message": message,
                "type": type_notification
            })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Marquer une notification comme lue
    # -----------------------------------------------
    @staticmethod
    def marquer_lue(id_notification: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE notifications
            SET lu = 1
            WHERE id_notification = :id
        """, {"id": id_notification})
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Marquer toutes les notifications d'un utilisateur comme lues
    # -----------------------------------------------
    @staticmethod
    def marquer_toutes_lues(id_utilisateur: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE notifications
            SET lu = 1
            WHERE id_utilisateur = :id
        """, {"id": id_utilisateur})
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Supprimer une notification
    # -----------------------------------------------
    @staticmethod
    def delete(id_notification: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM notifications
            WHERE id_notification = :id
        """, {"id": id_notification})
        connection.commit()
        cursor.close()
        connection.close()