
import tkinter as tk
from tkinter import ttk, messagebox

from Model import CHAMPS

LIBELLES = ("Titre", "Auteur", "Année", "Genre")


class VueBibliotheque:
    def __init__(self, racine):
        self.racine = racine
        racine.title("Bibliothèque personnelle")

        # Frame supérieure : saisie
        haut = ttk.Frame(racine, padding=10)
        haut.pack(fill="x")
        self.saisies = {}
        for i, (champ, libelle) in enumerate(zip(CHAMPS, LIBELLES)):
            ttk.Label(haut, text=libelle).grid(row=i, column=0, sticky="w", padx=5, pady=3)
            self.saisies[champ] = ttk.Entry(haut)
            self.saisies[champ].grid(row=i, column=1, sticky="ew", pady=3)
        haut.columnconfigure(1, weight=1)

        # Frame centrale : actions
        centre = ttk.Frame(racine, padding=5)
        centre.pack(fill="x")
        self.boutons = {}
        for nom in ("Ajouter", "Rechercher", "Modifier", "Supprimer", "Afficher tous", "Quitter"):
            self.boutons[nom] = ttk.Button(centre, text=nom)
            self.boutons[nom].pack(side="left", padx=3)

        # Couleurs pastel, texte sombre (contraste) ; rouge = action destructrice
        style = ttk.Style()
        style.theme_use("clam")
        for nom, couleur in (("Ajouter", "#c8e6c9"), ("Rechercher", "#bbdefb"),
                             ("Modifier", "#fff9c4"), ("Supprimer", "#ffcdd2"),
                             ("Afficher tous", "#bbdefb"), ("Quitter", "#e0e0e0")):
            style.configure(f"{nom}.TButton", background=couleur, foreground="black")
            style.map(f"{nom}.TButton", background=[("active", couleur)])
            self.boutons[nom].configure(style=f"{nom}.TButton")

        # Frame inférieure : affichage
        bas = ttk.Frame(racine, padding=10)
        bas.pack(fill="both", expand=True)
        self.table = ttk.Treeview(bas, columns=CHAMPS, show="headings", selectmode="browse")
        for champ, libelle in zip(CHAMPS, LIBELLES):
            self.table.heading(champ, text=libelle)
            self.table.column(champ, width=170)
        defil = ttk.Scrollbar(bas, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=defil.set)
        self.table.pack(side="left", fill="both", expand=True)
        defil.pack(side="right", fill="y")

    def get_inputs(self):
        return {c: e.get().strip() for c, e in self.saisies.items()}

    def set_inputs(self, valeurs=("", "", "", "")):
        for champ, valeur in zip(CHAMPS, valeurs):
            self.saisies[champ].delete(0, "end")
            self.saisies[champ].insert(0, valeur)

    def afficher_liste(self, livres):
        self.table.delete(*self.table.get_children())
        for ident, *infos in livres:
            self.table.insert("", "end", iid=str(ident), values=infos)

    def selection(self):
        choix = self.table.selection()
        return int(choix[0]) if choix else None

    def valeurs_selection(self):
        return self.table.item(self.table.selection()[0], "values")

    def info(self, message):
        messagebox.showinfo("Information", message)

    def erreur(self, message):
        messagebox.showerror("Erreur", message)

    def confirmer(self, question):
        return messagebox.askyesno("Confirmation", question, default="no")
