# 📚 SUPÉMON - Documentation Technique

## Table des matières
1. [Architecture du projet](#architecture-du-projet)
2. [Structures de données](#structures-de-données)
3. [Modules et responsabilités](#modules-et-responsabilités)
4. [Algorithmes clés](#algorithmes-clés)
5. [Gestion mémoire](#gestion-mémoire)
6. [Format de sauvegarde](#format-de-sauvegarde)
7. [Extensibilité](#extensibilité)
8. [Compilation](#compilation)

---

## Architecture du projet

### Structure des répertoires

```
Supemon/
├── include/           # Fichiers d'en-tête (.h)
│   ├── types.h        # Définitions des structures
│   ├── utils.h        # Fonctions utilitaires
│   ├── supemon.h      # Gestion des Supémons
│   ├── items.h        # Gestion des objets
│   ├── player.h       # Gestion du joueur
│   ├── combat.h       # Système de combat
│   ├── shop.h         # Système de boutique
│   ├── center.h       # Centre Supémon
│   ├── save.h         # Sauvegarde/Chargement
│   └── game.h         # Logique principale du jeu
├── src/               # Fichiers sources (.c)
│   ├── main.c         # Point d'entrée
│   ├── utils.c        # Implémentation utilitaires
│   ├── supemon.c      # Implémentation Supémons
│   ├── items.c        # Implémentation objets
│   ├── player.c       # Implémentation joueur
│   ├── combat.c       # Implémentation combat
│   ├── shop.c         # Implémentation boutique
│   ├── center.c       # Implémentation centre
│   ├── save.c         # Implémentation sauvegarde
│   └── game.c         # Implémentation jeu
├── docs/              # Documentation
├── obj/               # Fichiers objets (généré)
├── bin/               # Exécutable (généré)
└── Makefile           # Script de compilation
```

### Diagramme de dépendances

```
                    main.c
                       │
                       ▼
                    game.c
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
    combat.c        shop.c       center.c
        │              │              │
        └──────────────┼──────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
    player.c       items.c      supemon.c
        │              │              │
        └──────────────┼──────────────┘
                       │
                       ▼
                   utils.c
                       │
                       ▼
                   types.h
```

---

## Structures de données

### Ability (Capacité)

```c
typedef struct {
    char name[MAX_NAME_LENGTH];     // Nom de la capacité
    AbilityType type;               // Type (dégât ou buff)
    int value;                      // Valeur (dégâts ou bonus)
} Ability;
```

**Choix d'implémentation :** Les capacités sont définies statiquement pour simplifier la gestion mémoire et permettre le partage entre Supémons du même type.

### Supemon

```c
typedef struct {
    char name[MAX_NAME_LENGTH];
    SupemonId id;
    
    // Stats actuelles
    int level, experience;
    int hp, hp_max;
    int attack, defense, evasion, accuracy, speed;
    
    // Stats de base (niveau 1)
    int base_hp, base_attack, base_defense;
    int base_evasion, base_accuracy, base_speed;
    
    // Capacités
    Ability abilities[MAX_ABILITIES];
    int num_abilities;
} Supemon;
```

**Choix d'implémentation :**
- **Double set de stats** : Les stats de base permettent de recalculer proprement les stats à chaque niveau
- **Tableau fixe de capacités** : Évite l'allocation dynamique et simplifie la sérialisation
- **ID du type** : Permet de recréer un Supémon ou d'identifier son espèce

### Player (Joueur)

```c
typedef struct {
    char name[MAX_NAME_LENGTH];
    Supemon supemons[MAX_SUPEMONS];
    int num_supemons;
    int active_supemon_index;
    int supcoins;
    Inventory inventory;
} Player;
```

**Choix d'implémentation :**
- **Tableau fixe de Supémons** : Maximum 6, comme dans Pokémon
- **Index actif** : Référence directe au Supémon de combat
- **Inventaire intégré** : Simplifie la gestion et la sauvegarde

### CombatState (État de combat)

```c
typedef struct {
    Supemon* player_supemon;    // Pointeur vers le Supémon du joueur
    Supemon enemy_supemon;      // Copie du Supémon ennemi
    int items_used;
    bool is_active;
    
    // Buffs temporaires
    int player_atk_buff, player_def_buff, ...;
    int enemy_atk_buff, enemy_def_buff, ...;
} CombatState;
```

**Choix d'implémentation :**
- **Pointeur pour le joueur** : Les dégâts/soins persistent après le combat
- **Copie pour l'ennemi** : Indépendant, détruit après le combat
- **Buffs séparés** : Facile à réinitialiser entre les combats

---

## Modules et responsabilités

### utils.c - Utilitaires

| Fonction | Responsabilité |
|----------|----------------|
| `clear_screen()` | Effacer la console (portable) |
| `read_string()` | Lecture sécurisée de chaînes |
| `read_int()` | Lecture sécurisée d'entiers |
| `read_menu_choice()` | Validation des choix de menu |
| `random_range()` | Génération aléatoire bornée |
| `random_round()` | Arrondi probabiliste 50/50 |
| `print_bar()` | Affichage de barres de progression |

### supemon.c - Gestion des Supémons

| Fonction | Responsabilité |
|----------|----------------|
| `create_supemon()` | Créer un Supémon niveau 1 |
| `create_wild_supemon()` | Créer un Supémon sauvage |
| `level_up()` | Gérer la montée de niveau |
| `give_experience()` | Distribuer l'XP avec vérification de niveau |
| `recalculate_stats()` | Recalculer les stats selon le niveau |

**Algorithme de création :**
```
1. Initialiser la structure à zéro
2. Copier le template selon l'ID
3. Copier les stats de base
4. Initialiser les stats actuelles = stats de base
5. Copier les capacités du template
```

### combat.c - Système de combat

| Fonction | Responsabilité |
|----------|----------------|
| `init_combat()` | Initialiser un nouveau combat |
| `execute_combat_turn()` | Exécuter un tour complet |
| `execute_attack()` | Calculer et appliquer les dégâts |
| `attempt_flee()` | Tenter la fuite |
| `attempt_capture()` | Tenter la capture |
| `enemy_turn()` | IA ennemie (aléatoire) |

### save.c - Persistance

| Fonction | Responsabilité |
|----------|----------------|
| `save_game()` | Sérialiser l'état du joueur |
| `load_game()` | Désérialiser l'état du joueur |
| `save_exists()` | Vérifier l'existence d'une sauvegarde |

---

## Algorithmes clés

### Calcul des dégâts

```c
// Formule : ATK × Dégâts_Capacité / DEF
double raw_damage = (attack * ability_damage) / defense;
int final_damage = random_round(raw_damage);
```

**random_round()** : Si le résultat n'est pas entier, 50% de chance d'arrondir vers le haut, 50% vers le bas.

### Calcul du taux de touche

```c
// Formule : ACC / (ACC + EVA) + 0.1
double hit_rate = (double)accuracy / (accuracy + evasion) + 0.1;
bool hit = (random_roll <= hit_rate);
```

Le bonus de +0.1 garantit qu'une attaque a toujours au moins 10% de chances de toucher.

### Montée de niveau

```c
// Chaque niveau : +30% des stats de base
double multiplier = 1.0 + 0.3 * (level - 1);
stat = random_round(base_stat * multiplier);
```

**Exemple pour HP de base 10 :**
- Niveau 1 : 10 × 1.0 = 10
- Niveau 2 : 10 × 1.3 = 13
- Niveau 3 : 10 × 1.6 = 16
- Niveau 5 : 10 × 2.2 = 22

### XP requise par niveau

```c
// Niveau 1→2 : 500 XP
// Ensuite : +1000 par niveau
if (level == 1) return 500;
return 500 + (level - 1) * 1000;
```

| Niveau | XP cumulée |
|--------|------------|
| 2 | 500 |
| 3 | 2 000 |
| 4 | 4 500 |
| 5 | 8 000 |

---

## Gestion mémoire

### Principe : Pas d'allocation dynamique

Le projet utilise exclusivement des **tableaux de taille fixe** :

- `MAX_SUPEMONS = 6`
- `MAX_ABILITIES = 4`
- `MAX_INVENTORY = 99`
- `MAX_NAME_LENGTH = 50`

**Avantages :**
1. ✅ Pas de fuite mémoire possible
2. ✅ Sérialisation triviale (copie binaire)
3. ✅ Performance prévisible
4. ✅ Code plus simple et robuste

**Inconvénients :**
1. ❌ Limites fixes (contournées par des constantes raisonnables)
2. ❌ Mémoire potentiellement gaspillée

### Passage par pointeur

Les fonctions modifiant des structures utilisent des pointeurs :

```c
void level_up(Supemon* supemon);
bool add_supemon_to_player(Player* player, const Supemon* supemon);
```

Les fonctions de lecture utilisent `const` :

```c
void print_supemon_details(const Supemon* supemon);
bool is_supemon_ko(const Supemon* supemon);
```

---

## Format de sauvegarde

### Structure du fichier

```
+------------------+
| SaveHeader       |  16 + 4 = 20 octets
|   magic[16]      |  "SUPEMON_SAVE"
|   version        |  1
+------------------+
| Player.name      |  50 octets
+------------------+
| supcoins         |  4 octets
+------------------+
| num_supemons     |  4 octets
+------------------+
| active_index     |  4 octets
+------------------+
| Supemon[0]       |  ~300 octets chacun
| Supemon[1]       |
| ...              |
+------------------+
| Inventory        |  12 octets (3 × int)
+------------------+
```

### Validation

1. **Magic number** : Vérifie que c'est bien un fichier Supémon
2. **Version** : Permet la rétrocompatibilité future
3. **Limites** : Validation de `num_supemons` dans [0, MAX_SUPEMONS]

### Lecture/Écriture

```c
// Écriture binaire directe
fwrite(&player->supcoins, sizeof(int), 1, file);
fwrite(&player->supemons[i], sizeof(Supemon), 1, file);

// Lecture avec validation
if (fread(&supemon, sizeof(Supemon), 1, file) != 1) {
    // Erreur de lecture
}
```

---

## Extensibilité

### Ajouter un nouveau Supémon

1. Ajouter l'ID dans `enum SupemonId` (types.h)
2. Définir les capacités dans `BASE_ABILITIES` (supemon.c)
3. Ajouter le template dans `SUPEMON_TEMPLATES` (supemon.c)
4. Mettre à jour `NUM_STARTER_SUPEMONS`

### Ajouter un nouvel objet

1. Ajouter le type dans `enum ItemType` (types.h)
2. Ajouter l'info dans `ITEM_INFOS` (items.c)
3. Mettre à jour `NUM_ITEM_TYPES`
4. Implémenter l'effet si nouveau type

### Ajouter un type de capacité

1. Ajouter le type dans `enum AbilityType` (types.h)
2. Gérer le cas dans `execute_attack()` ou `apply_buff()` (combat.c)
3. Mettre à jour l'affichage dans `print_supemon_abilities()` (supemon.c)

---

## Compilation

### Avec Make

```bash
make          # Compile le projet
make run      # Compile et exécute
make clean    # Supprime les objets
make cleanall # Supprime tout
make rebuild  # Recompile depuis zéro
```

### Options du compilateur

| Option | Description |
|--------|-------------|
| `-Wall -Wextra` | Tous les avertissements |
| `-std=c99` | Standard C99 |
| `-I$(INC_DIR)` | Chemin des headers |
| `-O2` | Optimisation niveau 2 |
| `-lm` | Bibliothèque mathématique |

### Compilation conditionnelle

```c
#ifdef _WIN32
    #define CLEAR_COMMAND "cls"
#else
    #define CLEAR_COMMAND "clear"
#endif
```

---

## Tests recommandés

### Scénarios de test

1. **Nouvelle partie**
   - Créer un joueur
   - Sélectionner chaque Supémon de départ
   - Vérifier les stats initiales

2. **Combat**
   - Gagner un combat
   - Perdre un combat
   - Fuir avec succès/échec
   - Capturer un Supémon

3. **Progression**
   - Gagner de l'XP
   - Monter de niveau
   - Vérifier les stats

4. **Boutique**
   - Acheter des objets
   - Vendre des objets
   - Vérifier les limites

5. **Sauvegarde**
   - Sauvegarder
   - Quitter
   - Charger
   - Vérifier l'intégrité

---

## Limitations connues

1. **Pas de multijoueur**
2. **IA basique** (choix aléatoire)
3. **Pas d'évolutions de Supémons**
4. **Pas de types élémentaires**
5. **Limite de 6 Supémons par équipe**
6. **Encodage ASCII** (pas d'accents dans les noms)

---

## Ressources

- **C Standard Library** : stdio.h, stdlib.h, string.h, time.h
- **Mathématiques** : math.h (pour les calculs de stats)
- **Portabilité** : Testé sur Windows (MSVC/MinGW) et Linux (GCC)

---

*Documentation technique v1.0 - Supémon Project*
