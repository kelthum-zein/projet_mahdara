# models/paiement.py
# Modele representant la table paiements dans Oracle

from database import get_connection

class Paiement:

    # -----------------------------------------------
    # Recuperer tous les paiements
    # -----------------------------------------------
    @staticmethod
    def get_all():
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT p.id_paiement, p.id_eleve, e.nom,
                   p.mois, p.annee, p.montant,
                   p.statut, p.mode_paiement,
                   p.date_paiement, p.date_creation
            FROM paiements p
            JOIN eleves e ON p.id_eleve = e.id_eleve
            ORDER BY p.annee DESC, p.mois DESC
        """)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer un paiement par ID
    # -----------------------------------------------
    @staticmethod
    def get_by_id(id_paiement: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_paiement, id_eleve, mois, annee,
                   montant, statut, mode_paiement,
                   date_paiement, date_creation
            FROM paiements
            WHERE id_paiement = :id
        """, {"id": id_paiement})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer tous les paiements d'un eleve
    # -----------------------------------------------
    @staticmethod
    def get_by_eleve(id_eleve: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_paiement, id_eleve, mois, annee,
                   montant, statut, mode_paiement,
                   date_paiement, date_creation
            FROM paiements
            WHERE id_eleve = :id
            ORDER BY annee DESC, mois DESC
        """, {"id": id_eleve})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer les paiements d'un eleve par mois et annee
    # -----------------------------------------------
    @staticmethod
    def get_by_eleve_mois_annee(id_eleve: int, mois: int, annee: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id_paiement, id_eleve, mois, annee,
                   montant, statut, mode_paiement,
                   date_paiement, date_creation
            FROM paiements
            WHERE id_eleve = :id
            AND mois = :mois
            AND annee = :annee
        """, {"id": id_eleve, "mois": mois, "annee": annee})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row

    # -----------------------------------------------
    # Recuperer les paiements en retard
    # -----------------------------------------------
    @staticmethod
    def get_en_retard():
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT p.id_paiement, p.id_eleve, e.nom,
                   p.mois, p.annee, p.montant,
                   p.statut, p.date_creation
            FROM paiements p
            JOIN eleves e ON p.id_eleve = e.id_eleve
            WHERE p.statut IN ('En attente', 'Retard')
            ORDER BY p.annee, p.mois
        """)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Recuperer les paiements par mois et annee
    # -----------------------------------------------
    @staticmethod
    def get_by_mois_annee(mois: int, annee: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT p.id_paiement, p.id_eleve, e.nom,
                   p.mois, p.annee, p.montant,
                   p.statut, p.mode_paiement,
                   p.date_paiement, p.date_creation
            FROM paiements p
            JOIN eleves e ON p.id_eleve = e.id_eleve
            WHERE p.mois = :mois
            AND p.annee = :annee
            ORDER BY e.nom
        """, {"mois": mois, "annee": annee})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    # -----------------------------------------------
    # Calculer le total des paiements par mois et annee
    # -----------------------------------------------
    @staticmethod
    def get_total_by_mois_annee(mois: int, annee: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT SUM(montant)
            FROM paiements
            WHERE mois = :mois
            AND annee = :annee
            AND statut = 'Payé'
        """, {"mois": mois, "annee": annee})
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return row[0] if row[0] else 0

    # -----------------------------------------------
    # Enregistrer un paiement
    # -----------------------------------------------
    @staticmethod
    def create(id_eleve: int, mois: int, annee: int,
               montant: float, statut: str = 'En attente',
               mode_paiement: str = None, date_paiement=None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO paiements
                (id_eleve, mois, annee, montant,
                 statut, mode_paiement, date_paiement)
            VALUES
                (:id_eleve, :mois, :annee, :montant,
                 :statut, :mode_paiement, :date_paiement)
        """, {
            "id_eleve": id_eleve,
            "mois": mois,
            "annee": annee,
            "montant": montant,
            "statut": statut,
            "mode_paiement": mode_paiement,
            "date_paiement": date_paiement
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Modifier un paiement existant
    # -----------------------------------------------
    @staticmethod
    def update(id_paiement: int, montant: float, statut: str,
               mode_paiement: str = None, date_paiement=None):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE paiements
            SET montant = :montant,
                statut = :statut,
                mode_paiement = :mode_paiement,
                date_paiement = :date_paiement
            WHERE id_paiement = :id
        """, {
            "montant": montant,
            "statut": statut,
            "mode_paiement": mode_paiement,
            "date_paiement": date_paiement,
            "id": id_paiement
        })
        connection.commit()
        cursor.close()
        connection.close()

    # -----------------------------------------------
    # Supprimer un paiement
    # -----------------------------------------------
    @staticmethod
    def delete(id_paiement: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM paiements
            WHERE id_paiement = :id
        """, {"id": id_paiement})
        connection.commit()
        cursor.close()
        connection.close()