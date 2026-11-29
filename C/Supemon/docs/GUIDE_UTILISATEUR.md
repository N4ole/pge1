# 🎮 SUPÉMON - Guide de l'Utilisateur

## Table des matières
1. [Introduction](#introduction)
2. [Installation](#installation)
3. [Démarrage rapide](#démarrage-rapide)
4. [Menu principal](#menu-principal)
5. [Système de combat](#système-de-combat)
6. [Boutique](#boutique)
7. [Centre Supémon](#centre-supémon)
8. [Sauvegarde](#sauvegarde)
9. [Les Supémons](#les-supémons)
10. [Les Objets](#les-objets)
11. [Conseils](#conseils)

---

## Introduction

**Supémon** est un jeu de combat au tour par tour en ligne de commande inspiré des jeux Pokémon. Votre objectif est de capturer et entraîner des Supémons pour devenir le meilleur dresseur !

### Fonctionnalités principales
- Combat au tour par tour contre des Supémons sauvages
- Système de capture pour agrandir votre équipe
- Boutique pour acheter/vendre des objets
- Centre de soins gratuit
- Système de sauvegarde automatique

---

## Installation

### Prérequis
- Compilateur C (GCC recommandé)
- Make (optionnel mais recommandé)

### Compilation avec Make
```bash
cd Supemon
make
```

### Compilation manuelle (Windows)
```bash
gcc -Wall -Wextra -std=c99 -Iinclude -O2 src/*.c -o supemon.exe -lm
```

### Compilation manuelle (Linux/Mac)
```bash
gcc -Wall -Wextra -std=c99 -Iinclude -O2 src/*.c -o supemon -lm
```

### Lancement
```bash
# Avec Make
make run

# Ou directement
./bin/supemon      # Linux/Mac
.\bin\supemon.exe  # Windows
```

---

## Démarrage rapide

1. **Lancez le jeu**
2. **Choisissez "Nouvelle partie"** ou chargez une sauvegarde
3. **Entrez votre nom** de dresseur
4. **Sélectionnez votre premier Supémon** parmi les 3 disponibles
5. **Explorez le menu principal** et commencez vos aventures !

---

## Menu principal

Le menu principal vous offre les options suivantes :

| Option | Description |
|--------|-------------|
| **1. Into the wild** | Partez à la rencontre d'un Supémon sauvage |
| **2. Shop** | Achetez ou vendez des objets |
| **3. Supémon Center** | Soignez gratuitement vos Supémons |
| **4. Voir mes Supémons** | Consultez les détails de votre équipe |
| **5. Voir mon inventaire** | Affichez vos objets |
| **6. Quitter** | Sauvegardez et quittez le jeu |

---

## Système de combat

### Déroulement d'un combat

1. Un Supémon sauvage apparaît (même niveau que votre Supémon actif)
2. Le plus rapide attaque en premier (aléatoire si égalité de vitesse)
3. Choisissez une action parmi les options disponibles
4. Le combat continue jusqu'à la victoire, défaite, fuite ou capture

### Actions en combat

| Action | Description |
|--------|-------------|
| **1. Attaquer** | Utilisez une capacité de votre Supémon |
| **2. Changer de Supémon** | Changez votre Supémon actif (passe le tour) |
| **3. Utiliser un objet** | Utilisez un objet (max 4 par combat) |
| **4. Fuir** | Tentez de fuir le combat |
| **5. Capturer** | Tentez de capturer le Supémon ennemi |

### Formules de combat

**Dégâts :**
```
Dégâts = (ATK_Attaquant × Puissance_Capacité) / DEF_Défenseur
```

**Taux de touche :**
```
Taux = ACC_Attaquant / (ACC_Attaquant + EVA_Défenseur) + 0.1
```

**Taux de fuite :**
```
Taux = Vitesse_Joueur / (Vitesse_Joueur + Vitesse_Ennemi)
```

**Taux de capture :**
```
Taux = (HP_Max - HP_Actuel) / HP_Max - 0.5
```
> Plus l'ennemi a peu de HP, plus la capture est facile !

### Récompenses de victoire
- **Supcoins** : 100-500 aléatoire
- **Expérience** : (100-500) × niveau_ennemi

---

## Boutique

Dans la boutique, vous pouvez :

### Acheter des objets
Utilisez vos Supcoins pour acheter des potions et autres objets utiles.

### Vendre des objets
Vendez vos objets au **demi-prix d'achat** pour récupérer des Supcoins.

### Liste des objets

| Objet | Prix d'achat | Prix de vente | Effet |
|-------|--------------|---------------|-------|
| Potion | 100 | 50 | +5 HP |
| Super Potion | 300 | 150 | +10 HP |
| Rare Candy | 700 | 350 | +1 Niveau |

---

## Centre Supémon

Le Centre Supémon offre des **soins gratuits** pour tous vos Supémons !

- Visualisez l'état de santé de votre équipe
- Soignez tous vos Supémons en une seule fois
- Parfait après une série de combats difficiles

---

## Sauvegarde

### Sauvegarde automatique
Le jeu vous propose de sauvegarder lorsque vous quittez.

### Données sauvegardées
- Nom du dresseur
- Tous vos Supémons (stats, niveau, expérience)
- Votre inventaire
- Vos Supcoins

### Fichier de sauvegarde
`supemon_save.dat` (dans le dossier du jeu)

---

## Les Supémons

### Supémons disponibles

#### 🔥 Supmander
| Stat | Valeur |
|------|--------|
| HP | 10 |
| Attaque | 1 |
| Défense | 1 |
| Esquive | 1 |
| Précision | 2 |
| Vitesse | 1 |

**Capacités :**
- **Scratch** : 3 dégâts
- **Grawl** : +1 Attaque

#### 🌿 Supasaur
| Stat | Valeur |
|------|--------|
| HP | 9 |
| Attaque | 1 |
| Défense | 1 |
| Esquive | 3 |
| Précision | 2 |
| Vitesse | 2 |

**Capacités :**
- **Pound** : 2 dégâts
- **Foliage** : +1 Esquive

#### 💧 Supirtle
| Stat | Valeur |
|------|--------|
| HP | 11 |
| Attaque | 1 |
| Défense | 2 |
| Esquive | 2 |
| Précision | 1 |
| Vitesse | 2 |

**Capacités :**
- **Pound** : 2 dégâts
- **Shell** : +1 Défense

### Système de niveau

**Montée de niveau :**
- Toutes les stats augmentent de **30%** à chaque niveau
- Le Supémon est soigné à pleine vie

**XP requise :**
| Niveau | XP nécessaire |
|--------|---------------|
| 1 → 2 | 500 |
| 2 → 3 | 1 500 |
| 3 → 4 | 2 500 |
| 4 → 5 | 3 500 |
| ... | +1000 par niveau |

---

## Les Objets

### Potions

| Objet | Effet | Prix |
|-------|-------|------|
| **Potion** | Restaure 5 HP | 100 💰 |
| **Super Potion** | Restaure 10 HP | 300 💰 |

### Objets spéciaux

| Objet | Effet | Prix |
|-------|-------|------|
| **Rare Candy** | +1 niveau instantané | 700 💰 |

> **Limite en combat :** Maximum 4 objets par combat

---

## Conseils

### Pour bien démarrer
1. ✅ Combattez des Supémons sauvages pour gagner de l'XP
2. ✅ Utilisez le Centre Supémon après chaque combat
3. ✅ Économisez pour acheter des Super Potions
4. ✅ Capturez différents Supémons pour varier votre équipe

### Stratégies de combat
- 🎯 Utilisez les buffs au début du combat pour maximiser vos dégâts
- 🛡️ Shell/Foliage peuvent vous sauver contre des ennemis puissants
- 💨 La fuite est plus facile si vous êtes plus rapide
- ⚡ Capturez les ennemis quand ils ont peu de HP

### Gestion des ressources
- 💰 Gardez toujours quelques potions pour les urgences
- 🍬 Les Rare Candy sont utiles pour les situations difficiles
- 📦 Vendez les objets en surplus pour gagner des Supcoins

---

## Contrôles

Le jeu utilise une interface en ligne de commande simple :

- Entrez le **numéro** de votre choix dans les menus
- Tapez `o` ou `y` pour confirmer, `n` pour annuler
- Appuyez sur **Entrée** pour continuer après les messages

---

## Crédits

**Supémon** - Un jeu en C développé pour l'apprentissage de la programmation.

Inspiré par la franchise Pokémon de Nintendo/Game Freak.

---

*Bonne chance dans votre aventure, dresseur !* 🎮
