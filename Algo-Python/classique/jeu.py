# UNIQUEMENT interface graphique + roulement entres les joueurs

import tkinter as tk
from tkinter import messagebox, filedialog
from algorithmes import Algorithmes


class Jeu:

    def __init__(self, taille_case=60):

        self.taille_case = taille_case

        self.algo = Algorithmes()

        self.fenetre = tk.Tk()
        self.fenetre.title("Jeu des Amazones")

        self.canvas = None

        self.phase = "selection"
        self.case_selectionnee = None
        self.case_deplacement = None

        self.label_message = None

        self.creer_menu()

    def creer_menu(self):

        barre_menu = tk.Menu(self.fenetre)

        menu_fichier = tk.Menu(barre_menu, tearoff=0)
        menu_fichier.add_command(label="Nouveau jeu", command=self.nouveau_jeu)
        menu_fichier.add_separator()
        menu_fichier.add_command(label="Quitter", command=self.fenetre.quit)

        barre_menu.add_cascade(label="Fichier", menu=menu_fichier)

        self.fenetre.config(menu=barre_menu)

    def nouveau_jeu(self):

        nom_fichier = filedialog.askopenfilename(
            title="Choisir un plateau",
            filetypes=[("Fichiers texte", "*.txt"),
                       ("Tous les fichiers", "*.*")],
            initialdir="."
        )

        if not nom_fichier:
            return

        self.algo.charger_plateau(nom_fichier)

        self.phase = "selection"
        self.case_selectionnee = None
        self.case_deplacement = None

        self.creer_interface()

        self.dessiner_plateau()

        # Afficher le message de départ
        self.afficher_message("Tour du joueur Rouge - Sélectionnez un pion")

    def creer_interface(self):

        if self.canvas is not None:
            self.canvas.destroy()
        if self.label_message is not None:
            self.label_message.destroy()

        taille = self.algo.get_taille()
        taille_canvas = taille * self.taille_case

        self.canvas = tk.Canvas(
            self.fenetre,
            width=taille_canvas,
            height=taille_canvas,
            bg="white"
        )
        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.clic_souris)

        self.label_message = tk.Label(
            self.fenetre,
            text="",
            font=("Arial", 14),
            fg="blue"
        )
        self.label_message.pack(pady=10)

    def dessiner_plateau(self):

        self.canvas.delete("all")

        taille = self.algo.get_taille()

        for ligne in range(taille):
            for colonne in range(taille):

                x1 = colonne * self.taille_case
                y1 = ligne * self.taille_case

                x2 = x1 + self.taille_case
                y2 = y1 + self.taille_case

                if (ligne + colonne) % 2 == 0:
                    couleur = "#F0D9B5"
                else:
                    couleur = "#B58863"

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=couleur,
                    outline="black"
                )

        for ligne in range(taille):
            for colonne in range(taille):
                case = self.algo.get_case(ligne, colonne)

                centre_x = colonne * self.taille_case + self.taille_case // 2
                centre_y = ligne * self.taille_case + self.taille_case // 2

                rayon = int(self.taille_case * 0.4)

                if case == 1:
                    self.canvas.create_oval(
                        centre_x - rayon, centre_y - rayon,
                        centre_x + rayon, centre_y + rayon,
                        fill="red",
                        outline="darkred",
                        width=2
                    )

                elif case == 2:
                    self.canvas.create_oval(
                        centre_x - rayon, centre_y - rayon,
                        centre_x + rayon, centre_y + rayon,
                        fill="blue",
                        outline="darkblue",
                        width=2
                    )

                elif case == 3:

                    marge = int(self.taille_case * 0.2)
                    self.canvas.create_line(
                        colonne * self.taille_case + marge,
                        ligne * self.taille_case + marge,
                        (colonne + 1) * self.taille_case - marge,
                        (ligne + 1) * self.taille_case - marge,
                        fill="black",
                        width=3
                    )
                    self.canvas.create_line(
                        (colonne + 1) * self.taille_case - marge,
                        ligne * self.taille_case + marge,
                        colonne * self.taille_case + marge,
                        (ligne + 1) * self.taille_case - marge,
                        fill="black",
                        width=3
                    )

        if self.case_selectionnee is not None:
            ligne, colonne = self.case_selectionnee
            x1 = colonne * self.taille_case
            y1 = ligne * self.taille_case
            x2 = x1 + self.taille_case
            y2 = y1 + self.taille_case

            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                outline="yellow",
                width=4
            )

        if self.case_deplacement is not None:
            ligne, colonne = self.case_deplacement
            x1 = colonne * self.taille_case
            y1 = ligne * self.taille_case
            x2 = x1 + self.taille_case
            y2 = y1 + self.taille_case

            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                outline="green",
                width=4
            )

    def afficher_message(self, texte):
        self.label_message.config(text=texte)

    def clic_souris(self, event):

        colonne = event.x // self.taille_case
        ligne = event.y // self.taille_case

        taille = self.algo.get_taille()
        if ligne < 0 or ligne >= taille or colonne < 0 or colonne >= taille:
            return

        if self.phase == "selection":
            self.gerer_selection(ligne, colonne)

        elif self.phase == "deplacement":
            self.gerer_deplacement(ligne, colonne)

        elif self.phase == "fleche":
            self.gerer_fleche(ligne, colonne)

    def gerer_selection(self, ligne, colonne):

        if not self.algo.peut_selectionner(ligne, colonne):

            joueur = "Rouge" if self.algo.get_joueur_actuel() == 1 else "Bleu"
            self.afficher_message(f"Sélectionnez un pion {joueur} !")
            return

        self.case_selectionnee = (ligne, colonne)

        self.phase = "deplacement"

        self.dessiner_plateau()

        self.afficher_message("Cliquez sur une case pour déplacer le pion")

    def gerer_deplacement(self, ligne, colonne):

        ligne_depart, col_depart = self.case_selectionnee

        if self.algo.peut_selectionner(ligne, colonne):
            self.case_selectionnee = (ligne, colonne)
            self.dessiner_plateau()
            self.afficher_message(
                "Nouveau pion sélectionné - Cliquez où le déplacer")
            return

        if not self.algo.peut_deplacer_vers(ligne_depart, col_depart, ligne, colonne):
            self.afficher_message(
                "Déplacement invalide ! Choisissez une autre case")
            return

        self.algo.deplacer_pion(ligne_depart, col_depart, ligne, colonne)

        self.case_deplacement = (ligne, colonne)
        self.case_selectionnee = None

        self.phase = "fleche"

        self.dessiner_plateau()

        self.afficher_message("Cliquez où tirer la flèche")

    def gerer_fleche(self, ligne, colonne):

        ligne_tir, col_tir = self.case_deplacement

        if not self.algo.peut_tirer_fleche(ligne_tir, col_tir, ligne, colonne):
            self.afficher_message("Tir invalide ! Choisissez une autre case")
            return

        self.algo.tirer_fleche(ligne_tir, col_tir, ligne, colonne)

        if self.algo.partie_terminee():
            self.fin_de_partie()
            return

        self.algo.changer_joueur()

        self.phase = "selection"
        self.case_selectionnee = None
        self.case_deplacement = None

        self.dessiner_plateau()

        joueur = "Rouge" if self.algo.get_joueur_actuel() == 1 else "Bleu"
        self.afficher_message(
            f"Tour du joueur {joueur} - Sélectionnez un pion")

    def fin_de_partie(self):

        if self.algo.get_joueur_actuel() == 1:
            gagnant = "Bleu"
        else:
            gagnant = "Rouge"

        self.dessiner_plateau()

        self.afficher_message(f"Victoire du joueur {gagnant} !")

        rejouer = messagebox.askyesno(
            "Partie terminée",
            f"Le joueur {gagnant} a gagné !\n\nVoulez-vous rejouer ?"
        )

        if rejouer:
            self.nouveau_jeu()
        else:
            self.fenetre.quit()

    def demarrer(self):
        self.fenetre.mainloop()
