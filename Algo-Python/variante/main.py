from jeu import Jeu
import tkinter as tk
from tkinter import messagebox


def choisir_mode():
   
    root = tk.Tk()
    root.withdraw()
    
    reponse = messagebox.askyesno(
        "Mode de jeu",
        "Choisissez le mode de jeu :\n\n"
        "OUI = Mode CAPTURE\n"
        "(Pour gagner,  vous devrez capturer tous les pions enemis.)\n\n"
        "NON = Mode CLASSIQUE\n"
        "(Pour gagner, vous devrez bloquer tous les pions enemis à l'aides des flèches ou des bordures du plateau.v)"
    )
    
    root.destroy()
    
    return reponse


if __name__ == "__main__":

    avec_capture = choisir_mode()

    jeu = Jeu(taille_case=60, avec_capture=avec_capture)
    
    jeu.nouveau_jeu()
    
    jeu.demarrer()
