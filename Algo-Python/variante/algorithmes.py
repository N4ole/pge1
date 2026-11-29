# UNIQUEMENT logique de jeu


class Algorithmes:
    
    def __init__(self, avec_capture=False):

        self.taille = 0
        
        self.plateau = []
       
        self.joueur_actuel = 1
        
        self.avec_capture = avec_capture
    
    def charger_plateau(self, nom_fichier):
    
        
        with open(nom_fichier, 'r') as fichier:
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
    
    def get_case(self, ligne, colonne):

        if 0 <= ligne < self.taille and 0 <= colonne < self.taille:
            return self.plateau[ligne][colonne]
        return -1  # Hors limites
    
    def get_joueur_actuel(self):

        return self.joueur_actuel
    
    def get_avec_capture(self):

        return self.avec_capture
    
    def peut_selectionner(self, ligne, colonne):

        case = self.get_case(ligne, colonne)
        return case == self.joueur_actuel
    
    def chemin_libre(self, ligne_depart, col_depart, ligne_arrivee, col_arrivee):
        
        diff_ligne = ligne_arrivee - ligne_depart
        diff_col = col_arrivee - col_depart
        
        if diff_ligne != 0:
            dx = diff_ligne // abs(diff_ligne)
        else:
            dx = 0
        
        if diff_col != 0:
            dy = diff_col // abs(diff_col)
        else:
            dy = 0
        
        ligne_actuelle = ligne_depart
        col_actuelle = col_depart
        
        while True:
            
            ligne_actuelle += dx
            col_actuelle += dy
            
            if ligne_actuelle == ligne_arrivee and col_actuelle == col_arrivee:
               
                return self.get_case(ligne_actuelle, col_actuelle) == 0

            if self.get_case(ligne_actuelle, col_actuelle) != 0:
                return False
    
    def chemin_libre_pour_capture(self, ligne_depart, col_depart, ligne_arrivee, col_arrivee):
        
        
        diff_ligne = ligne_arrivee - ligne_depart
        diff_col = col_arrivee - col_depart
        
        if diff_ligne != 0:
            dx = diff_ligne // abs(diff_ligne)
        else:
            dx = 0
        
        if diff_col != 0:
            dy = diff_col // abs(diff_col)
        else:
            dy = 0
        
        ligne_actuelle = ligne_depart + dx
        col_actuelle = col_depart + dy

        while ligne_actuelle != ligne_arrivee or col_actuelle != col_arrivee:
            if self.get_case(ligne_actuelle, col_actuelle) != 0:
                return False
            
            ligne_actuelle += dx
            col_actuelle += dy
        
        return True
    
    def peut_deplacer_vers(self, ligne_depart, col_depart, ligne_arrivee, col_arrivee):
    
        if not (0 <= ligne_depart < self.taille and 0 <= col_depart < self.taille):
            return False
        if not (0 <= ligne_arrivee < self.taille and 0 <= col_arrivee < self.taille):
            return False
        
        if ligne_depart == ligne_arrivee and col_depart == col_arrivee:
            return False
        
        diff_ligne = ligne_arrivee - ligne_depart
        diff_col = col_arrivee - col_depart
        
        if diff_ligne != 0 and diff_col != 0 and abs(diff_ligne) != abs(diff_col):
            return False
        
        case_arrivee = self.get_case(ligne_arrivee, col_arrivee)
        
        if self.avec_capture:
            
            if case_arrivee == 3:
                return False
            
            if case_arrivee == self.joueur_actuel:
                return False
            
            return self.chemin_libre_pour_capture(
                ligne_depart, col_depart,
                ligne_arrivee, col_arrivee
            )
        
        else:
            
            if case_arrivee != 0:
                return False
            
            return self.chemin_libre(
                ligne_depart, col_depart,
                ligne_arrivee, col_arrivee
            )
    
    def deplacer_pion(self, ligne_depart, col_depart, ligne_arrivee, col_arrivee):
        
        pion = self.get_case(ligne_depart, col_depart)
        capture_effectuee = False

        if self.avec_capture:
            case_arrivee = self.get_case(ligne_arrivee, col_arrivee)
            if case_arrivee != 0 and case_arrivee != pion:
                capture_effectuee = True

        self.plateau[ligne_depart][col_depart] = 0
        
        self.plateau[ligne_arrivee][col_arrivee] = pion
        
        return capture_effectuee
    
    def peut_tirer_fleche(self, ligne_depart, col_depart, ligne_arrivee, col_arrivee):

        if not (0 <= ligne_depart < self.taille and 0 <= col_depart < self.taille):
            return False
        if not (0 <= ligne_arrivee < self.taille and 0 <= col_arrivee < self.taille):
            return False
        
        if ligne_depart == ligne_arrivee and col_depart == col_arrivee:
            return False
        
        diff_ligne = ligne_arrivee - ligne_depart
        diff_col = col_arrivee - col_depart

        if diff_ligne != 0 and diff_col != 0 and abs(diff_ligne) != abs(diff_col):
            return False

        if self.get_case(ligne_arrivee, col_arrivee) != 0:
            return False
        
        return self.chemin_libre(ligne_depart, col_depart, ligne_arrivee, col_arrivee)
    
    def tirer_fleche(self, ligne, colonne):
        
        self.plateau[ligne][colonne] = 3
    
    def changer_joueur(self):
        
        if self.joueur_actuel == 1:
            self.joueur_actuel = 2
        else:
            self.joueur_actuel = 1
    
    def pion_peut_bouger(self, ligne, colonne):
       
        directions = [
            (-1, 0), (1, 0), (0, 1), (0, -1),
            (-1, 1), (-1, -1), (1, 1), (1, -1)
        ]
        
        for dx, dy in directions:
            distance = 1
            while True:
                ligne_test = ligne + dx * distance
                col_test = colonne + dy * distance
                
                if not (0 <= ligne_test < self.taille and 0 <= col_test < self.taille):
                    break
                
                case_test = self.get_case(ligne_test, col_test)
                
                if self.avec_capture:
                    if case_test == 0: 
                        return True
                    elif case_test != self.joueur_actuel and case_test != 3:  
                        return True
                    else: 
                        break
                else:
                   
                    if case_test == 0:
                        return True
                    else:
                        break
                
                distance += 1
        
        return False
    
    def partie_terminee(self):
        
        if self.avec_capture:
            
            nombre_pions = 0
            
            for ligne in range(self.taille):
                for colonne in range(self.taille):
                    if self.get_case(ligne, colonne) == self.joueur_actuel:
                        nombre_pions += 1
            
            
            return nombre_pions == 0
        
        else:
            
            for ligne in range(self.taille):
                for colonne in range(self.taille):
                    case = self.get_case(ligne, colonne)
                    
                    if case == self.joueur_actuel:
                        if self.pion_peut_bouger(ligne, colonne):
                            return False
            
            return True
