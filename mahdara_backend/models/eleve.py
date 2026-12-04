# models/eleve.py
# Modele representant la table eleves dans Oracle

from database import get_connection

class Eleve:

    # -----------------------------------------------
    # Recuperer tous les eleves
    # -----------------------------------------------
    @staticmethod
    def get_all():
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_eleve, nom, date_naissance, niveau,
                   id_parent, id_enseignant,
                   hizb_actuel, thum_actuel, progression_cible
            FROM eleves
            ORDER BY nom
        """)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer un eleve par ID
    # -----------------------------------------------
    @staticmethod
    def get_by_id(id_eleve: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_eleve, nom, date_naissance, niveau,
                   id_parent, id_enseignant,
                   hizb_actuel, thum_actuel, progression_cible
            FROM eleves
            WHERE id_eleve = :id
        """, {"id": id_eleve})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer les eleves d'un enseignant
    # -----------------------------------------------
    @staticmethod
    def get_by_enseignant(id_enseignant: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_eleve, nom, date_naissance, niveau,
                   id_parent, id_enseignant,
                   hizb_actuel, thum_actuel, progression_cible
            FROM eleves
            WHERE id_enseignant = :id
            ORDER BY nom
        """, {"id": id_enseignant})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer les eleves d'un enseignant ou son delegue
    # -----------------------------------------------
    @staticmethod
    def get_by_enseignant_ou_delegue(id_utilisateur: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT e.id_eleve, e.nom, e.date_naissance, e.niveau,
                   e.id_parent, e.id_enseignant,
                   e.hizb_actuel, e.thum_actuel, e.progression_cible
            FROM eleves e
            WHERE e.id_enseignant = :id1
            OR e.id_enseignant IN (
                SELECT id_enseignant_principal
                FROM delegation_enseignant
                WHERE id_enseignant_delegue = :id2
                AND actif = 1
            )
            ORDER BY e.nom
        """, {"id1": id_utilisateur, "id2": id_utilisateur})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer les eleves d'un parent
    # -----------------------------------------------
    @staticmethod
    def get_by_parent(id_parent: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_eleve, nom, date_naissance, niveau,
                   id_parent, id_enseignant,
                   hizb_actuel, thum_actuel, progression_cible
            FROM eleves
            WHERE id_parent = :id
            ORDER BY nom
        """, {"id": id_parent})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Creer un nouvel eleve
    # -----------------------------------------------
    @staticmethod
    def create(nom: str, date_naissance, niveau: str,
               id_parent: int, id_enseignant: int,
               progression_cible: float = 1):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO eleves
                (nom, date_naissance, niveau, id_parent, id_enseignant, progression_cible)
            VALUES
                (:nom, :date_naissance, :niveau, :id_parent, :id_enseignant, :progression_cible)
        """, {
            "nom": nom,
            "date_naissance": date_naissance,
            "niveau": niveau,
            "id_parent": id_parent,
            "id_enseignant": id_enseignant,
            "progression_cible": progression_cible
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Modifier un eleve existant
    # -----------------------------------------------
    @staticmethod
    def update(id_eleve: int, nom: str, niveau: str,
               id_enseignant: int, progression_cible: float):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE eleves
            SET nom = :nom,
                niveau = :niveau,
                id_enseignant = :id_enseignant,
                progression_cible = :progression_cible
            WHERE id_eleve = :id
        """, {
            "nom": nom,
            "niveau": niveau,
            "id_enseignant": id_enseignant,
            "progression_cible": progression_cible,
            "id": id_eleve
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Mettre a jour la progression cible d'un eleve
    # -----------------------------------------------
    @staticmethod
    def update_progression_cible(id_eleve: int, progression_cible: float):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE eleves
            SET progression_cible = :progression_cible
            WHERE id_eleve = :id
        """, {
            "progression_cible": progression_cible,
            "id": id_eleve
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Mettre a jour le hizb et thum actuel d'un eleve
    # -----------------------------------------------
    @staticmethod
    def update_position(id_eleve: int, hizb_actuel: int, thum_actuel: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE eleves
            SET hizb_actuel = :hizb_actuel,
                thum_actuel = :thum_actuel
            WHERE id_eleve = :id
        """, {
            "hizb_actuel": hizb_actuel,
            "thum_actuel": thum_actuel,
            "id": id_eleve
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Supprimer un eleve
    # -----------------------------------------------
    @staticmethod
    def delete(id_eleve: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM eleves
            WHERE id_eleve = :id
        """, {"id": id_eleve})
        connection.commit()
        cursor.close()
        connection.close()