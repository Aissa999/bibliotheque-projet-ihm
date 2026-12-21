import tkinter as tk
from tkinter import ttk, messagebox


class View:
    """View : widgets Tkinter uniquement. Aucun accès direct à SQLite."""

    def __init__(self, root):
        self.root = root
        self.root.title("Bibliothèque personnelle")
        self.root.geometry("900x620")
        self.root.minsize(760, 520)

        self.titre_var = tk.StringVar()
        self.auteur_var = tk.StringVar()
        self.annee_var = tk.StringVar()
        self.genre_var = tk.StringVar()
        self.critere_var = tk.StringVar(value="Titre")
        self.recherche_var = tk.StringVar()

        self.creer_interface()

    def creer_interface(self):
        principal = ttk.Frame(self.root, padding=15)
        principal.pack(fill="both", expand=True)

        ttk.Label(
            principal, text="Bibliothèque personnelle",
            font=("Arial", 20, "bold")
        ).pack(pady=(0, 15))

        # Zone de saisie (frame supérieure)
        formulaire = ttk.LabelFrame(
            principal, text="Informations du livre", padding=10
        )
        formulaire.pack(fill="x", pady=5)

        champs = [
            ("Titre", self.titre_var),
            ("Auteur", self.auteur_var),
            ("Année", self.annee_var),
            ("Genre", self.genre_var)
        ]

        for ligne, (texte, variable) in enumerate(champs):
            ttk.Label(formulaire, text=texte + " :").grid(
                row=ligne, column=0, sticky="w", padx=6, pady=5
            )
            ttk.Entry(formulaire, textvariable=variable, width=42).grid(
                row=ligne, column=1, sticky="ew", padx=6, pady=5
            )

        formulaire.columnconfigure(1, weight=1)

        # Zone de recherche
        recherche = ttk.LabelFrame(
            principal, text="Recherche d'un livre", padding=10
        )
        recherche.pack(fill="x", pady=7)

        ttk.Label(recherche, text="Critère :").grid(
            row=0, column=0, padx=5, pady=5
        )
        self.critere_combo = ttk.Combobox(
            recherche, textvariable=self.critere_var,
            values=["Titre", "Auteur", "Année", "Genre"],
            state="readonly", width=12
        )
        self.critere_combo.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(recherche, text="Valeur :").grid(
            row=0, column=2, padx=5, pady=5
        )
        ttk.Entry(
            recherche, textvariable=self.recherche_var
        ).grid(row=0, column=3, sticky="ew", padx=5, pady=5)
        recherche.columnconfigure(3, weight=1)

        # Zone des boutons d'action : placée AVANT la zone extensible
        # pour que les six boutons restent toujours visibles.
        actions = ttk.Frame(principal)
        actions.pack(fill="x", pady=(8, 4))

        self.btn_ajouter = ttk.Button(actions, text="Ajouter")
        self.btn_rechercher = ttk.Button(actions, text="Rechercher")
        self.btn_modifier = ttk.Button(actions, text="Modifier")
        self.btn_supprimer = ttk.Button(actions, text="Supprimer")
        self.btn_tout = ttk.Button(actions, text="Afficher tous")
        self.btn_quitter = ttk.Button(actions, text="Quitter")

        boutons = [
            self.btn_ajouter, self.btn_rechercher, self.btn_modifier,
            self.btn_supprimer, self.btn_tout, self.btn_quitter
        ]
        for bouton in boutons:
            bouton.pack(side="left", padx=3, expand=True, fill="x")

        # Zone d'affichage : elle prend l'espace restant au-dessus des actions.
        affichage = ttk.LabelFrame(
            principal, text="Liste des livres", padding=8
        )
        affichage.pack(fill="both", expand=True, pady=7)

        colonnes = ("id", "titre", "auteur", "annee", "genre")
        self.table = ttk.Treeview(
            affichage, columns=colonnes, show="headings",
            selectmode="browse"
        )
        entetes = {
            "id": "ID",
            "titre": "Titre",
            "auteur": "Auteur",
            "annee": "Année",
            "genre": "Genre"
        }
        largeurs = {"id": 45, "titre": 220, "auteur": 190,
                    "annee": 90, "genre": 150}

        for colonne in colonnes:
            self.table.heading(colonne, text=entetes[colonne])
            self.table.column(
                colonne, width=largeurs[colonne],
                anchor="center" if colonne in ("id", "annee") else "w"
            )

        scrollbar = ttk.Scrollbar(
            affichage, orient="vertical", command=self.table.yview
        )
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")


    # Fonctions demandées dans le sujet
    def get_inputs(self):
        return (
            self.titre_var.get().strip(),
            self.auteur_var.get().strip(),
            self.annee_var.get().strip(),
            self.genre_var.get().strip()
        )

    def set_inputs(self, livre):
        _, titre, auteur, annee, genre = livre
        self.titre_var.set(titre)
        self.auteur_var.set(auteur)
        self.annee_var.set(str(annee))
        self.genre_var.set(genre)

    def afficher_liste(self, livres):
        for element in self.table.get_children():
            self.table.delete(element)

        for livre in livres:
            self.table.insert("", "end", values=livre)

    def obtenir_selection(self):
        selection = self.table.selection()
        if not selection:
            return None
        return self.table.item(selection[0], "values")

    def vider_champs(self):
        self.titre_var.set("")
        self.auteur_var.set("")
        self.annee_var.set("")
        self.genre_var.set("")

    def afficher_message(self, titre, message):
        messagebox.showinfo(titre, message)

    def afficher_erreur(self, message):
        messagebox.showerror("Erreur", message)

    def confirmer(self, titre, message):
        return messagebox.askyesno(titre, message)

    def demander_quitter(self):
        return messagebox.askyesno(
            "Quitter", "Voulez-vous vraiment fermer l'application ?"
        )
