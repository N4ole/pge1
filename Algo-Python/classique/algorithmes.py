# UNIQUEMENT logique de jeu, graphique dans jeu.py (et roulement players)

class Algorithmes:

    def __init__(self):
        self.taille = 0
        self.plateau = []
        self.joueur_actuel = 1

    def charger_plateau(self, nom):
        with open(nom, 'r') as fichier:
            lignes = fichier.readlines()
            self.taille = int(lignes[0].strip())
            self.plateau = []

            for i in range(self.taille):
                ligne_texte = lignes[i+1].strip()
                valeurs = ligne_texte.split()

                ligne_plateau = []
                for val in valeurs:
                    if val == 'R':
                        ligne_plateau.append(1)
                    elif val == 'B':
                        ligne_plateau.append(2)
                    else:
                        ligne_plateau.append(0)
                self.plateau.append(ligne_plateau)

        self.joueur_actuel = 1

    def get_taille(self):
        return self.taille

    def get_case(self, ligne, colone):

        if ligne < 0 or ligne >= self.taille:
            return -1
        if colone < 0 or colone >= self.taille:
            return -1

        return self.plateau[ligne][colone]

    def get_joueur_actuel(self):
        return self.joueur_actuel

    def peut_selectionner(self, ligne, colone):

        case = self.get_case(ligne, colone)

        return case == self.joueur_actuel

    def chemin_libre(self, ligne_depart, col_depart, ligne_arrive, col_arrive):

        if ligne_arrive > ligne_depart:
            dx = 1
        elif ligne_arrive < ligne_depart:
            dx = -1
        else:
            dx = 0

        if col_arrive > col_depart:
            dy = 1
        elif col_arrive < col_depart:
            dy = -1
        else:
            dy = 0

        if dx == 0 and dy == 0:

            return False

        ligne_actuelle = ligne_depart + dx
        col_actuelle = col_depart + dy

        while ligne_actuelle != ligne_arrive or col_actuelle != col_arrive:

            case = self.get_case(ligne_actuelle, col_actuelle)

            if case != 0:
                return False

            ligne_actuelle += dx
            col_actuelle += dy

        return True

    def peut_deplacer_vers(self, ligne_depart, col_depart, ligne_arrive, col_arrive):

        if ligne_arrive < 0 or ligne_arrive >= self.taille:
            return False
        if col_arrive < 0 or col_arrive >= self.taille:
            return False

        case_arrive = self.get_case(ligne_arrive, col_arrive)
        if case_arrive != 0:
            return False

        case_depart = self.get_case(ligne_depart, col_depart)
        if case_depart != 1 and case_depart != 2:
            return False

        return self.chemin_libre(ligne_depart, col_depart, ligne_arrive, col_arrive)

    def deplacer_pion(self, ligne_depart, col_depart, ligne_arrive, col_arrive):

        pion = self.get_case(ligne_depart, col_depart)

        self.plateau[ligne_depart][col_depart] = 0

        self.plateau[ligne_arrive][col_arrive] = pion

    def peut_tirer_fleche(self, ligne_depart, col_depart, ligne_arrive, col_arrive):

        if ligne_arrive < 0 or ligne_arrive >= self.taille:
            return False
        if col_arrive < 0 or col_arrive >= self.taille:
            return False

        case_arrivee = self.get_case(ligne_arrive, col_arrive)
        if case_arrivee != 0:
            return False

        return self.chemin_libre(ligne_depart, col_depart, ligne_arrive, col_arrive)

    def tirer_fleche(self, ligne_depart, col_depart, ligne_arrive, col_arrive):
        self.plateau[ligne_arrive][col_arrive] = 3

    def changer_joueur(self):

        if self.joueur_actuel == 1:
            self.joueur_actuel = 2
        else:
            self.joueur_actuel = 1

    def pion_peut_bouger(self, ligne, colonne):

        directions = [
            (-1, -1),
            (-1,  0),
            (-1,  1),
            (0, -1),
            (0,  1),
            (1, -1),
            (1,  0),
            (1,  1)
        ]

        for dx, dy in directions:
            distance = 1

            while True:

                nouvelle_ligne = ligne + (dx * distance)
                nouvelle_colonne = colonne + (dy * distance)

                if nouvelle_ligne < 0 or nouvelle_ligne >= self.taille:
                    break
                if nouvelle_colonne < 0 or nouvelle_colonne >= self.taille:
                    break

                case = self.get_case(nouvelle_ligne, nouvelle_colonne)

                if case == 0:
                    return True

                else:
                    break
                distance += 1

        return False

    def partie_terminee(self):

        for ligne in range(self.taille):
            for colonne in range(self.taille):
                case = self.get_case(ligne, colonne)

                if case == self.joueur_actuel:

                    if self.pion_peut_bouger(ligne, colonne):
                        return False

        return True
