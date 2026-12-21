from tkinter import messagebox


class Controller:
    """Controller : validation, événements et coordination View/Model."""

    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.connecter_evenements()
        self.afficher_tous()

    def connecter_evenements(self):
        self.view.btn_ajouter.config(command=self.ajouter)
        self.view.btn_rechercher.config(command=self.rechercher)
        self.view.btn_modifier.config(command=self.modifier)
        self.view.btn_supprimer.config(command=self.supprimer)
        self.view.btn_tout.config(command=self.afficher_tous)
        self.view.btn_quitter.config(command=self.quitter)
        self.view.table.bind("<<TreeviewSelect>>", self.selectionner_livre)

    def valider_inputs(self):
        titre, auteur, annee_texte, genre = self.view.get_inputs()

        if not titre or not auteur or not annee_texte or not genre:
            raise ValueError("Veuillez remplir les quatre champs.")

        try:
            annee = int(annee_texte)
        except ValueError:
            raise ValueError("L'année doit être un nombre entier.")

        if annee < 0 or annee > 9999:
            raise ValueError("Veuillez saisir une année valide.")

        return titre, auteur, annee, genre

    def ajouter(self):
        try:
            donnees = self.valider_inputs()
            self.model.ajouter_livre(*donnees)
            self.afficher_tous()
            self.view.vider_champs()
            self.view.afficher_message("Succès", "Le livre a été ajouté.")
        except ValueError as erreur:
            self.view.afficher_erreur(str(erreur))
        except Exception as erreur:
            self.view.afficher_erreur(f"Impossible d'ajouter le livre : {erreur}")

    def rechercher(self):
        valeur = self.view.recherche_var.get().strip()
        if not valeur:
            self.view.afficher_erreur("Saisissez une valeur à rechercher.")
            return

        try:
            livres = self.model.rechercher(
                self.view.critere_var.get(), valeur
            )
            self.view.afficher_liste(livres)
            if not livres:
                self.view.afficher_message(
                    "Recherche", "Aucun livre correspondant n'a été trouvé."
                )
        except Exception as erreur:
            self.view.afficher_erreur(f"Erreur de recherche : {erreur}")

    def selectionner_livre(self, _event=None):
        livre = self.view.obtenir_selection()
        if livre:
            self.view.set_inputs(livre)

    def modifier(self):
        livre = self.view.obtenir_selection()
        if not livre:
            self.view.afficher_erreur(
                "Sélectionnez d'abord un livre dans la liste."
            )
            return

        try:
            donnees = self.valider_inputs()
            nombre = self.model.modifier(int(livre[0]), *donnees)
            self.afficher_tous()
            self.view.vider_champs()
            if nombre:
                self.view.afficher_message(
                    "Succès", "Les informations du livre ont été modifiées."
                )
        except ValueError as erreur:
            self.view.afficher_erreur(str(erreur))
        except Exception as erreur:
            self.view.afficher_erreur(f"Impossible de modifier le livre : {erreur}")

    def supprimer(self):
        livre = self.view.obtenir_selection()
        if not livre:
            self.view.afficher_erreur(
                "Sélectionnez d'abord un livre dans la liste."
            )
            return

        confirmation = self.view.confirmer(
            "Confirmation",
            f"Voulez-vous supprimer le livre « {livre[1]} » ?"
        )
        if not confirmation:
            return

        try:
            self.model.supprimer(int(livre[0]))
            self.afficher_tous()
            self.view.vider_champs()
            self.view.afficher_message("Succès", "Le livre a été supprimé.")
        except Exception as erreur:
            self.view.afficher_erreur(f"Impossible de supprimer le livre : {erreur}")

    def afficher_tous(self):
        try:
            livres = self.model.tout_afficher()
            self.view.afficher_liste(livres)
        except Exception as erreur:
            self.view.afficher_erreur(f"Impossible d'afficher les livres : {erreur}")

    def quitter(self):
        if self.view.demander_quitter():
            self.view.root.destroy()
