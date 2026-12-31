
import os
import sqlite3

CHAMPS = ("titre", "auteur", "annee", "genre")


class ModeleBibliotheque:
    def __init__(self, fichier=None):
        fichier = fichier or os.path.join(os.path.dirname(os.path.abspath(__file__)), "bibliotheque.db")
        self.cnx = sqlite3.connect(fichier)
        with self.cnx:
            self.cnx.execute("""CREATE TABLE IF NOT EXISTS livres (
                id INTEGER PRIMARY KEY AUTOINCREMENT, titre TEXT NOT NULL,
                auteur TEXT NOT NULL, annee INTEGER NOT NULL, genre TEXT NOT NULL)""")

    def ajouter_livre(self, livre):
        with self.cnx:
            self.cnx.execute("INSERT INTO livres (titre, auteur, annee, genre) VALUES (?, ?, ?, ?)",
                             [livre[c] for c in CHAMPS])

    def modifier(self, ident, livre):
        with self.cnx:
            self.cnx.execute("UPDATE livres SET titre=?, auteur=?, annee=?, genre=? WHERE id=?",
                             [livre[c] for c in CHAMPS] + [ident])

    def supprimer(self, ident):
        with self.cnx:
            self.cnx.execute("DELETE FROM livres WHERE id=?", (ident,))

    def rechercher(self, criteres):
        """Combine (ET) les critères remplis ; aucun critère = tous les livres."""
        conditions, valeurs = [], []
        for champ in CHAMPS:  # noms de colonnes fixes, valeurs paramétrées
            if criteres.get(champ):
                conditions.append(f"{champ} LIKE ?")
                valeurs.append(f"%{criteres[champ]}%")
        sql = "SELECT id, titre, auteur, annee, genre FROM livres"
        if conditions:
            sql += " WHERE " + " AND ".join(conditions)
        return self.cnx.execute(sql + " ORDER BY titre", valeurs).fetchall()

    def tout_afficher(self):
        return self.rechercher({})

    def fermer(self):
        self.cnx.close()
