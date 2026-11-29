# Manuel du Jeu — Taupes et Compagnie

---

## Comment lancer le jeu

Il faut avoir **Python 3** installé (version 3.8 minimum). Y'a rien d'autre à installer, tout est inclus.

1. Ouvrir un terminal
2. Aller dans le dossier du projet : `cd chemin/vers/projet`
3. Lancer : `python main.py`

---

## Les règles

### Le but

Le but c'est d'être le premier à amener une de ses taupes jusqu'à la **Pelle d'Or**, qui est le trou central du plateau le plus profond.

### La mise en place

Le jeu se joue de 2 à 4 joueurs. Chaque joueur a un certain nombre de taupes :
- 2 joueurs : 10 taupes chacun
- 3 joueurs : 7 taupes
- 4 joueurs : 6 taupes

Il y a plusieurs plateaux empilés (4 en mode classique, 3 à 6 en mode perso). La partie commence sur la Surface (le plateau du dessus).

### Phase 1 : placer ses taupes

Chaque joueur place ses taupes à tour de rôle sur les cases libres de la surface. On peut pas poser sur un trou.

### Phase 2 : se déplacer

A chaque tour :
1. Cliquer sur **"Tirer un disque"** → ça donne un nombre (1 à 4)
2. Cliquer sur une de ses taupes → les destinations possibles s'affichent en vert
3. Cliquer sur la destination

Les déplacements se font en ligne droite uniquement, et on peut pas sauter par-dessus une autre taupe.

### Les cases champignon 🍄

Si une taupe arrive sur une case champignon, le joueur a un **tour bonus** : il peut retirer un disque et rejouer. Par contre le 2ème mouvement peut pas finir sur un autre champignon.

### Les trous et le soulèvement

Les trous sont les cercles blancs. Quand une taupe rentre dans un trou, elle y reste.

Quand tous les trous sont remplis → **soulèvement** ! Les taupes dans les trous descendent au plateau d'en dessous. Les taupes qui étaient PAS dans un trou sont éliminées.

### Le plateau du fond (Roche)

C'est le plateau bleu. Le trou au centre c'est la Pelle d'Or. Le premier à y mettre une taupe gagne !

A 2 joueurs, y'a une règle en plus : seuls les chemins "pleins" (pas en pointillés) mènent au trou central.

### Élimination

Si un joueur perd toutes ses taupes pendant un soulèvement, il est éliminé.

---

## Les modes de jeu

### Partie locale (classique)
Menu principal → Partie Locale → Mode Classique. C'est le mode normal avec 4 plateaux fixes. On peut faire tourner les plateaux avant de commencer.

### Partie locale (personnalisable)
Menu principal → Partie Locale → Mode Personnalisable. On choisit le nombre de plateaux (3 à 6) et les trous sont placés aléatoirement.

### Contre l'ordinateur
Menu principal → Contre l'Ordinateur. On choisit 2, 3 ou 4 joueurs. Le joueur 1 c'est nous, les autres sont des bots (ils jouent au hasard).

### En réseau
**Pour héberger :** Menu → Réseau → Héberger, choisir le nombre de joueurs, donner son IP aux autres, attendre qu'ils se connectent, puis lancer.

**Pour rejoindre :** Menu → Réseau → Rejoindre, entrer l'IP du serveur et son pseudo, cliquer sur Connexion, attendre le lancement.

---

## L'interface

A gauche : le plateau avec les taupes, trous et cases spéciales. Les cases vertes montrent où on peut aller.

A droite : un panneau avec le joueur actif, le disque tiré, le score de chaque équipe, et l'historique des actions.
