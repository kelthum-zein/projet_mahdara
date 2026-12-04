# models/delegation_enseignant.py
# Modele representant la table delegation_enseignant dans Oracle

from database import get_connection

class DelegationEnseignant:

    # -----------------------------------------------
    # Recuperer toutes les delegations actives
    # -----------------------------------------------
    @staticmethod
    def get_all_actives():
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT d.id_delegation,
                   d.id_enseignant_principal, u1.nom AS nom_principal,
                   d.id_enseignant_delegue, u2.nom AS nom_delegue,
                   d.date_debut, d.date_fin, d.actif
            FROM delegation_enseignant d
            JOIN utilisateurs u1 ON d.id_enseignant_principal = u1.id_utilisateur
            JOIN utilisateurs u2 ON d.id_enseignant_delegue = u2.id_utilisateur
            WHERE d.actif = 1
            ORDER BY d.date_debut DESC
        """)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer toutes les delegations (actives et inactives)
    # -----------------------------------------------
    @staticmethod
    def get_all():
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT d.id_delegation,
                   d.id_enseignant_principal, u1.nom AS nom_principal,
                   d.id_enseignant_delegue, u2.nom AS nom_delegue,
                   d.date_debut, d.date_fin, d.actif
            FROM delegation_enseignant d
            JOIN utilisateurs u1 ON d.id_enseignant_principal = u1.id_utilisateur
            JOIN utilisateurs u2 ON d.id_enseignant_delegue = u2.id_utilisateur
            ORDER BY d.date_debut DESC
        """)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer une delegation par ID
    # -----------------------------------------------
    @staticmethod
    def get_by_id(id_delegation: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT d.id_delegation,
                   d.id_enseignant_principal, u1.nom AS nom_principal,
                   d.id_enseignant_delegue, u2.nom AS nom_delegue,
                   d.date_debut, d.date_fin, d.actif
            FROM delegation_enseignant d
            JOIN utilisateurs u1 ON d.id_enseignant_principal = u1.id_utilisateur
            JOIN utilisateurs u2 ON d.id_enseignant_delegue = u2.id_utilisateur
            WHERE d.id_delegation = :id
        """, {"id": id_delegation})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer la delegation active d'un enseignant principal
    # -----------------------------------------------
    @staticmethod
    def get_active_by_principal(id_enseignant_principal: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT d.id_delegation,
                   d.id_enseignant_principal, u1.nom AS nom_principal,
                   d.id_enseignant_delegue, u2.nom AS nom_delegue,
                   d.date_debut, d.date_fin, d.actif
            FROM delegation_enseignant d
            JOIN utilisateurs u1 ON d.id_enseignant_principal = u1.id_utilisateur
            JOIN utilisateurs u2 ON d.id_enseignant_delegue = u2.id_utilisateur
            WHERE d.id_enseignant_principal = :id
            AND d.actif = 1
        """, {"id": id_enseignant_principal})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer la delegation active d'un enseignant delegue
    # -----------------------------------------------
    @staticmethod
    def get_active_by_delegue(id_enseignant_delegue: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT d.id_delegation,
                   d.id_enseignant_principal, u1.nom AS nom_principal,
                   d.id_enseignant_delegue, u2.nom AS nom_delegue,
                   d.date_debut, d.date_fin, d.actif
            FROM delegation_enseignant d
            JOIN utilisateurs u1 ON d.id_enseignant_principal = u1.id_utilisateur
            JOIN utilisateurs u2 ON d.id_enseignant_delegue = u2.id_utilisateur
            WHERE d.id_enseignant_delegue = :id
            AND d.actif = 1
        """, {"id": id_enseignant_delegue})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Creer une delegation
    # -----------------------------------------------
    @staticmethod
    def create(id_enseignant_principal: int, id_enseignant_delegue: int,
               date_debut, date_fin=None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO delegation_enseignant
                (id_enseignant_principal, id_enseignant_delegue,
                 date_debut, date_fin)
            VALUES
                (:id_enseignant_principal, :id_enseignant_delegue,
                 :date_debut, :date_fin)
        """, {
            "id_enseignant_principal": id_enseignant_principal,
            "id_enseignant_delegue": id_enseignant_delegue,
            "date_debut": date_debut,
            "date_fin": date_fin
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Desactiver une delegation
    # -----------------------------------------------
    @staticmethod
    def desactiver(id_delegation: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE delegation_enseignant
            SET actif = 0
            WHERE id_delegation = :id
        """, {"id": id_delegation})
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Supprimer une delegation
    # -----------------------------------------------
    @staticmethod
    def delete(id_delegation: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM delegation_enseignant
            WHERE id_delegation = :id
        """, {"id": id_delegation})
        connection.commit()
        cursor.close()
        connection.close()