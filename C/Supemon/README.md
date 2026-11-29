# Supémon 🎮

Un jeu de combat de Supémons au tour par tour en ligne de commande, développé en C.

## Fonctionnalités

- ⚔️ Combats au tour par tour contre des Supémons sauvages
- 🎯 Système de capture pour agrandir votre équipe
- 📈 Progression avec système d'expérience et de niveaux
- 🛒 Boutique pour acheter/vendre des objets
- 🏥 Centre de soins gratuit
- 💾 Système de sauvegarde/chargement

## Installation

### Prérequis

- GCC ou tout compilateur C compatible C99
- Make (optionnel)

### Compilation

```bash
# Avec Make
make

# Sans Make (Windows)
gcc -Wall -Wextra -std=c99 -Iinclude -O2 src/*.c -o supemon.exe -lm

# Sans Make (Linux/Mac)
gcc -Wall -Wextra -std=c99 -Iinclude -O2 src/*.c -o supemon -lm
```

### Exécution

```bash
# Avec Make
make run

# Directement
./bin/supemon      # Linux/Mac
.\bin\supemon.exe  # Windows
```

## Les Supémons

| Supémon | HP | ATK | DEF | EVA | ACC | SPD | Capacités |
|---------|:--:|:---:|:---:|:---:|:---:|:---:|-----------|
| 🔥 Supmander | 10 | 1 | 1 | 1 | 2 | 1 | Scratch, Grawl |
| 🌿 Supasaur | 9 | 1 | 1 | 3 | 2 | 2 | Pound, Foliage |
| 💧 Supirtle | 11 | 1 | 2 | 2 | 1 | 2 | Pound, Shell |

## Les Objets

| Objet | Prix | Effet |
|-------|:----:|-------|
| Potion | 100 💰 | +5 HP |
| Super Potion | 300 💰 | +10 HP |
| Rare Candy | 700 💰 | +1 Niveau |

## Documentation

- [Guide de l'utilisateur](docs/GUIDE_UTILISATEUR.md)
- [Documentation technique](docs/DOCUMENTATION_TECHNIQUE.md)

## Structure du projet

```
Supemon/
├── include/        # Headers (.h)
├── src/            # Sources (.c)
├── docs/           # Documentation
├── obj/            # Fichiers objets (généré)
├── bin/            # Exécutable (généré)
└── Makefile
```

## Licence

Projet éducatif - Libre d'utilisation.

---

*Inspiré par la franchise Pokémon de Nintendo/Game Freak* 🎮
