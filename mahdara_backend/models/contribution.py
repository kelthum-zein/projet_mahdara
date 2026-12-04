# models/contribution.py
# Modele representant la table contributions dans Oracle

from database import get_connection

class Contribution:

    # -----------------------------------------------
    # Recuperer toutes les contributions
    # -----------------------------------------------
    @staticmethod
    def get_all():
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT c.id_contribution, c.id_utilisateur, u.nom,
                   c.type_don, c.montant, c.numero_transfert,
                   c.message_remerciement, c.date_contribution,
                   c.statut, c.commentaire
            FROM contributions c
            LEFT JOIN utilisateurs u ON c.id_utilisateur = u.id_utilisateur
            ORDER BY c.date_contribution DESC
        """)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer une contribution par ID
    # -----------------------------------------------
    @staticmethod
    def get_by_id(id_contribution: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT c.id_contribution, c.id_utilisateur, u.nom,
                   c.type_don, c.montant, c.numero_transfert,
                   c.message_remerciement, c.date_contribution,
                   c.statut, c.commentaire
            FROM contributions c
            LEFT JOIN utilisateurs u ON c.id_utilisateur = u.id_utilisateur
            WHERE c.id_contribution = :id
        """, {"id": id_contribution})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer les contributions d'un utilisateur
    # -----------------------------------------------
    @staticmethod
    def get_by_utilisateur(id_utilisateur: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_contribution, id_utilisateur, type_don,
                   montant, numero_transfert, message_remerciement,
                   date_contribution, statut, commentaire
            FROM contributions
            WHERE id_utilisateur = :id
            ORDER BY date_contribution DESC
        """, {"id": id_utilisateur})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer les contributions en attente
    # -----------------------------------------------
    @staticmethod
    def get_en_attente():
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT c.id_contribution, c.id_utilisateur, u.nom,
                   c.type_don, c.montant, c.numero_transfert,
                   c.date_contribution, c.statut
            FROM contributions c
            LEFT JOIN utilisateurs u ON c.id_utilisateur = u.id_utilisateur
            WHERE c.statut = 'En attente'
            ORDER BY c.date_contribution
        """)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Calculer le total des contributions confirmees
    # -----------------------------------------------
    @staticmethod
    def get_total_confirme():
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT SUM(montant)
            FROM contributions
            WHERE statut = 'Confirme'
        """)
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row[0] if row[0] else 0

    # -----------------------------------------------
    # Enregistrer une contribution
    # -----------------------------------------------
    @staticmethod
    def create(id_utilisateur: int, type_don: str, montant: float,
               date_contribution, numero_transfert: str = None,
               message_remerciement: str = None,
               commentaire: str = None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO contributions
                (id_utilisateur, type_don, montant, date_contribution,
                 numero_transfert, message_remerciement, commentaire)
            VALUES
                (:id_utilisateur, :type_don, :montant, :date_contribution,
                 :numero_transfert, :message_remerciement, :commentaire)
        """, {
            "id_utilisateur": id_utilisateur,
            "type_don": type_don,
            "montant": montant,
            "date_contribution": date_contribution,
            "numero_transfert": numero_transfert,
            "message_remerciement": message_remerciement,
            "commentaire": commentaire
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Confirmer une contribution
    # -----------------------------------------------
    @staticmethod
    def confirmer(id_contribution: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE contributions
            SET statut = 'Confirme'
            WHERE id_contribution = :id
        """, {"id": id_contribution})
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Supprimer une contribution
    # -----------------------------------------------
    @staticmethod
    def delete(id_contribution: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM contributions
            WHERE id_contribution = :id
        """, {"id": id_contribution})
        connection.commit()
        cursor.close()
        connection.close()