
import tkinter as tk

from Model import ModeleBibliotheque
from View import VueBibliotheque
from Controller import ControleurBibliotheque

if __name__ == "__main__":
    racine = tk.Tk()
    controleur = ControleurBibliotheque(ModeleBibliotheque(), VueBibliotheque(racine))
    controleur.demarrer()
    racine.mainloop()
