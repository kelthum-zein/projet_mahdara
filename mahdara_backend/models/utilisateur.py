# models/utilisateur.py
# Modele representant la table utilisateurs dans Oracle

from database import get_connection

class Utilisateur:

    # -----------------------------------------------
    # Recuperer un utilisateur par email
    # -----------------------------------------------
    @staticmethod
    def get_by_email(email: str):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_utilisateur, nom, role, mot_de_passe, telephone, actif
            FROM utilisateurs
            WHERE email = :email
        """, {"email": email})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer un utilisateur par ID
    # -----------------------------------------------
    @staticmethod
    def get_by_id(id_utilisateur: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_utilisateur, nom, role, email, telephone, actif
            FROM utilisateurs
            WHERE id_utilisateur = :id
        """, {"id": id_utilisateur})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer tous les utilisateurs
    # -----------------------------------------------
    @staticmethod
    def get_all():
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_utilisateur, nom, role, email, telephone, actif
            FROM utilisateurs
            ORDER BY date_creation DESC
        """)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Creer un nouvel utilisateur
    # -----------------------------------------------
    @staticmethod
    def create(nom: str, email: str, mot_de_passe: str, role: str, telephone: str = None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO utilisateurs (nom, email, mot_de_passe, role, telephone)
            VALUES (:nom, :email, :mot_de_passe, :role, :telephone)
        """, {
            "nom": nom,
            "email": email,
            "mot_de_passe": mot_de_passe,
            "role": role,
            "telephone": telephone
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Modifier un utilisateur existant
    # -----------------------------------------------
    @staticmethod
    def update(id_utilisateur: int, nom: str, email: str, telephone: str):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE utilisateurs
            SET nom = :nom, email = :email, telephone = :telephone
            WHERE id_utilisateur = :id
        """, {
            "nom": nom,
            "email": email,
            "telephone": telephone,
            "id": id_utilisateur
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Supprimer un utilisateur
    # -----------------------------------------------
    @staticmethod
    def delete(id_utilisateur: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM utilisateurs
            WHERE id_utilisateur = :id
        """, {"id": id_utilisateur})
        connection.commit()
        cursor.close()
        connection.close()