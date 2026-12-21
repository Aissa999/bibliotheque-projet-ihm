import sqlite3


class Model:
    """Model : gestion de SQLite et des opérations sur les livres."""

    def __init__(self, nom_base="bibliotheque.db"):
        self.nom_base = nom_base
        self.creer_table()

    def connexion(self):
        return sqlite3.connect(self.nom_base)

    def creer_table(self):
        with self.connexion() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS livres (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    titre TEXT NOT NULL,
                    auteur TEXT NOT NULL,
                    annee INTEGER NOT NULL,
                    genre TEXT NOT NULL
                )
            """)

    def ajouter_livre(self, titre, auteur, annee, genre):
        with self.connexion() as conn:
            conn.execute(
                "INSERT INTO livres (titre, auteur, annee, genre) VALUES (?, ?, ?, ?)",
                (titre, auteur, annee, genre)
            )

    def rechercher(self, critere, valeur):
        colonnes = {
            "Titre": "titre",
            "Auteur": "auteur",
            "Année": "annee",
            "Genre": "genre"
        }
        colonne = colonnes.get(critere)
        if colonne is None:
            raise ValueError("Critère de recherche invalide.")

        with self.connexion() as conn:
            curseur = conn.execute(
                f"""SELECT id, titre, auteur, annee, genre
                    FROM livres
                    WHERE CAST({colonne} AS TEXT) LIKE ?
                    ORDER BY id""",
                (f"%{valeur.strip()}%",)
            )
            return curseur.fetchall()

    def modifier(self, livre_id, titre, auteur, annee, genre):
        with self.connexion() as conn:
            curseur = conn.execute("""
                UPDATE livres
                SET titre = ?, auteur = ?, annee = ?, genre = ?
                WHERE id = ?
            """, (titre, auteur, annee, genre, livre_id))
            return curseur.rowcount

    def supprimer(self, livre_id):
        with self.connexion() as conn:
            curseur = conn.execute(
                "DELETE FROM livres WHERE id = ?", (livre_id,)
            )
            return curseur.rowcount

    def tout_afficher(self):
        with self.connexion() as conn:
            curseur = conn.execute("""
                SELECT id, titre, auteur, annee, genre
                FROM livres
                ORDER BY id
            """)
            return curseur.fetchall()
