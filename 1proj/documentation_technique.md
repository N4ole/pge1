# Documentation Technique — Taupes et Compagnie

**Projet 1PROJ**  
**Date :** Mai 2026

---

## 1. Pourquoi Python et Tkinter ?

On a choisi **Python** parce que c'est le langage qu'on utilise en cours et qu'on le maitrise assez bien. C'est pratique car il a déjà tout ce qu'il faut dans la bibliothèque standard : les sockets pour le réseau, les threads, json pour sérialiser les données, etc. Pas besoin d'installer quoi que ce soit en plus.

Pour la partie graphique, on utilise **Tkinter** qui est livré de base avec Python. Le prof nous a dit qu'on n'avait pas le droit d'utiliser des technos web (HTML/CSS), donc Tkinter était le choix le plus simple. Le widget `Canvas` permet de dessiner des formes (polygones, cercles, lignes) et c'est largement suffisant pour afficher notre plateau hexagonal.

On avait pensé à Pygame mais il faut l'installer avec pip et ça aurait compliqué le déploiement. PyQt5 était trop complexe pour ce qu'on avait besoin de faire.

---

## 2. Architecture du code

Le code est découpé en plusieurs fichiers pour que chacun puisse travailler sur sa partie sans conflits :

```
projet/
├── core/                   # Logique du jeu
│   ├── constants.py        # Toutes les constantes (couleurs, tailles, etc.)
│   ├── hex_grid.py         # Fonctions mathématiques pour la grille hexagonale
│   ├── game_state.py       # L'état du jeu (pions, trous, tours, règles)
│   ├── ai.py               # Le bot qui joue au hasard
│   └── board_generator.py  # Génération aléatoire des plateaux
├── network/                # Partie réseau
│   ├── protocol.py         # Envoi/réception de messages JSON
│   ├── server.py           # Le serveur qui héberge la partie
│   └── client.py           # Le client qui se connecte
├── gui/                    # Interface graphique
│   ├── drawing.py          # Dessin des taupes, hexagones, disques
│   └── app.py              # Fenêtre principale, menus, écrans
└── main.py                 # Point d'entrée (lance l'appli)
```

---

## 3. Structures de données

### Le plateau

Chaque case est repérée par un couple **(q, r)** en coordonnées axiales. C'est un système qu'on a trouvé dans un tuto sur les grilles hexagonales. Le plateau de rayon 4 contient 61 cases.

```python
# Toutes les cases du plateau
cells = [(q, r) for q in range(-4, 5) for r in range(-4, 5)
         if abs(q + r) <= 4]
```

On stocke aussi ces cases dans un `set` pour pouvoir vérifier rapidement si une position existe.

### Les pions

Les pions sont dans un **dictionnaire** avec la position comme clé et le numéro du joueur comme valeur :
```python
pions = {(2, -1): 0, (-1, 2): 1, (0, 0): 0}
# joueur 0 a un pion en (2,-1) et au centre, joueur 1 en (-1,2)
```

On a choisi un dict parce que ça permet de vérifier en O(1) si une case est occupée, ce qui est utile quand on valide les déplacements.

### Les trous et cases spéciales

Ce sont des `set` de positions :
```python
holes = {(2, -1), (-1, 2), ...}      # trous
specials = {(-2, 0), (3, -3), ...}    # cases champignon
```

### Les disques

Chaque joueur a une liste de disques. On pioche au hasard dans ceux pas encore tirés :
```python
discs = [[1, 2, 2, 3, 3, 4], ...]  # un tableau par joueur
disc_visible = [[], ...]             # indices des disques déjà tirés
```

### L'état global (GameState)

La classe `GameState` regroupe tout : le numéro du joueur actif, la phase de jeu (POSE ou MOVE), les pions, les trous, etc. C'est cette classe qui applique les règles.

---

## 4. Interface graphique

L'interface est faite avec Tkinter. On a un Canvas de 860x740 pour le plateau et un panneau de 290px sur la droite pour les infos (scores, journal, bouton d'action).

Les menus utilisent aussi des Canvas avec des rectangles dessinés pour faire des boutons "en bois" (on a essayé de faire un thème cohérent autour du monde souterrain des taupes).

Pour dessiner une taupe, on superpose plusieurs formes : un cercle pour le corps, des ovales pour les oreilles et les yeux, et un triangle pour le casque de mineur.

---

## 5. La grille hexagonale

Toute la gestion des hexagones est faite à la main dans `hex_grid.py`, sans bibliothèque externe.

### Conversion coordonnées → pixels

Pour afficher un hexagone "flat-top" on utilise ces formules :
```
x = centre_x + taille × (3/2 × q)
y = centre_y + taille × (√3/2 × q + √3 × r)
```

### Conversion pixels → coordonnées (pour les clics)

Quand le joueur clique, on fait la transformation inverse puis on arrondit pour trouver la case la plus proche (algorithme d'arrondi cubique).

### Rotation

Pour faire tourner les plateaux de 60°, on utilise la formule : `(q', r') = (-r, q+r)`. On l'applique N fois pour tourner de N×60°.

---

## 6. Déplacement des pions

Un déplacement est valide si :
- C'est en **ligne droite** (une des 6 directions hexagonales)
- La distance correspond exactement au disque tiré
- Le chemin est libre (pas de pion sur les cases intermédiaires)
- La case d'arrivée est libre

Pour vérifier la ligne droite, on calcule le vecteur direction et on regarde s'il correspond à une des 6 directions hex : (1,0), (-1,0), (0,1), (0,-1), (1,-1), (-1,1).

Il y a aussi des règles spéciales :
- Sur le plateau bleu (fond) à 2 joueurs, le trou central n'est accessible que par les chemins pleins
- En tour bonus (case champignon), on ne peut pas finir sur une autre case champignon

---

## 7. Passage d'un plateau à un autre (soulèvement)

Le soulèvement se déclenche quand **tous les trous** du plateau actuel sont remplis par des pions.

Voilà ce qui se passe :
1. On garde seulement les pions qui sont dans des trous (les autres sont éliminés)
2. Si c'est le plateau le plus profond, le joueur dans le trou central gagne
3. Sinon on descend d'un plateau (`layer -= 1`) et on charge les nouveaux trous/spéciales
4. Si un joueur n'a plus de pions du tout, il est éliminé de la partie

En mode classique, les trous sont prédéfinis et on les fait tourner selon l'orientation choisie au début. En mode custom, ils sont générés aléatoirement.

---

## 8. Génération aléatoire des plateaux

Le fichier `board_generator.py` gère le mode personnalisable (3 à 6 plateaux).

Le nombre de trous augmente du fond vers la surface : 1, 4, 8, 13, 19, 26. Le plateau du fond a toujours 1 seul trou au centre (la Pelle d'Or).

La contrainte principale c'est que **2 plateaux consécutifs ne doivent pas avoir de trous au même endroit**. Pour ça, quand on génère les trous d'un plateau, on enlève d'abord les positions déjà utilisées par le plateau précédent. Si y'a pas assez de place (cas rare avec beaucoup de plateaux), on relâche un peu la contrainte.

On place aussi 4 cases spéciales par plateau (sauf la surface), sur des cases qui ne sont ni des trous ni le centre.

---

## 9. Communication réseau

### Fonctionnement général

Le mode réseau marche en **client-serveur** : un joueur lance le serveur et les autres se connectent. La communication se fait en TCP sur le port 5555.

Les messages sont en **JSON séparés par des retours à la ligne** (`\n`). C'est simple à parser et ça gère bien les messages qui arrivent en morceaux.

### Les messages

Du client vers le serveur :
- `{"type": "join", "name": "Joueur 1"}` — pour se connecter
- `{"type": "action", "action": "place", "q": 2, "r": -1}` — pour poser un pion
- `{"type": "action", "action": "draw_disc"}` — pour tirer un disque
- `{"type": "action", "action": "move", "q": 3, "r": -2}` — pour déplacer

Le serveur renvoie l'état complet du jeu après chaque action (`GameState.to_dict()`).

### La concurrence

Chaque client a son propre thread côté serveur. On utilise un `Lock` pour protéger l'accès au GameState. Les callbacks vers Tkinter passent par `root.after()` pour rester dans le thread principal.

---

## 10. Intelligence artificielle

L'IA est assez basique : elle joue **au hasard**. À chaque tour elle regarde tous les coups possibles et en choisit un aléatoirement. C'est pas très malin mais ça suffit pour tester et jouer en solo.

Le code est dans `core/ai.py`. Les tours de l'IA sont joués automatiquement avec un petit délai (600ms) pour que le joueur ait le temps de voir ce qui se passe.
