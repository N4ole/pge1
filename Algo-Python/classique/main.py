# lancement du programme

from jeu import Jeu

if __name__ == "__main__":
    jeu = Jeu(taille_case=60)
    
    jeu.nouveau_jeu()
    
    jeu.demarrer()
