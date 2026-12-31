


class ControleurBibliotheque:
    def __init__(self, modele, vue):
        self.modele = modele
        self.vue = vue

    def demarrer(self):
        actions = {"Ajouter": self.ajouter, "Rechercher": self.rechercher,
                   "Modifier": self.modifier, "Supprimer": self.supprimer,
                   "Afficher tous": self.tout_afficher, "Quitter": self.quitter}
        for nom, action in actions.items():
            self.vue.boutons[nom].config(command=action)
        self.vue.table.bind("<<TreeviewSelect>>", self.selectionner)
        self.tout_afficher()

    def _saisie_valide(self):
        livre = self.vue.get_inputs()
        if not all(livre.values()):
            self.vue.erreur("Tous les champs sont obligatoires.")
        elif not livre["annee"].isdecimal():
            self.vue.erreur("L'année doit être un nombre.")
        else:
            return livre
        return None

    def _terminer(self, message):
        self.vue.set_inputs()
        self.tout_afficher()
        self.vue.info(message)

    def tout_afficher(self):
        self.vue.afficher_liste(self.modele.tout_afficher())

    def ajouter(self):
        livre = self._saisie_valide()
        if livre:
            self.modele.ajouter_livre(livre)
            self._terminer("Livre ajouté.")

    def rechercher(self):
        criteres = self.vue.get_inputs()
        if not any(criteres.values()):
            self.vue.erreur("Saisissez un critère de recherche.")
            return
        self.vue.afficher_liste(self.modele.rechercher(criteres))

    def selectionner(self, evenement=None):
        if self.vue.selection() is not None:
            self.vue.set_inputs(self.vue.valeurs_selection())

    def modifier(self):
        ident = self.vue.selection()
        if ident is None:
            self.vue.erreur("Sélectionnez un livre.")
            return
        livre = self._saisie_valide()
        if livre:
            self.modele.modifier(ident, livre)
            self._terminer("Livre modifié.")

    def supprimer(self):
        ident = self.vue.selection()
        if ident is None:
            self.vue.erreur("Sélectionnez un livre.")
        elif self.vue.confirmer("Supprimer ce livre ?"):
            self.modele.supprimer(ident)
            self._terminer("Livre supprimé.")

    def quitter(self):
        self.modele.fermer()
        self.vue.racine.destroy()
