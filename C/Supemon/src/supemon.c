/**
 * @file supemon.c
 * @brief Implémentation de la gestion des Supémons
 */

#include "supemon.h"
#include "utils.h"
#include <stdio.h>
#include <string.h>
#include <math.h>

/*============================================================================
 * DONNÉES STATIQUES - DÉFINITIONS DES SUPÉMONS DE BASE
 *============================================================================*/

/**
 * @brief Définitions des capacités de base
 */
static const Ability BASE_ABILITIES[] = {
    // Capacités de Supmander
    {"Scratch", ABILITY_DAMAGE, 3},
    {"Grawl", ABILITY_BUFF_ATK, 1},
    
    // Capacités de Supasaur
    {"Pound", ABILITY_DAMAGE, 2},
    {"Foliage", ABILITY_BUFF_EVA, 1},
    
    // Capacités de Supirtle (utilise aussi Pound)
    {"Shell", ABILITY_BUFF_DEF, 1}
};

/**
 * @brief Structure pour les stats de base d'un Supémon
 */
typedef struct {
    const char* name;
    int hp, atk, def, eva, acc, spd;
    int ability_indices[2];  // Indices dans BASE_ABILITIES
} SupemonTemplate;

/**
 * @brief Templates des Supémons de base
 */
static const SupemonTemplate SUPEMON_TEMPLATES[] = {
    // Supmander : HP 10, ATK 1, DEF 1, EVA 1, ACC 2, SPD 1
    {"Supmander", 10, 1, 1, 1, 2, 1, {0, 1}},  // Scratch, Grawl
    
    // Supasaur : HP 9, ATK 1, DEF 1, EVA 3, ACC 2, SPD 2
    {"Supasaur", 9, 1, 1, 3, 2, 2, {2, 3}},    // Pound, Foliage
    
    // Supirtle : HP 11, ATK 1, DEF 2, EVA 2, ACC 1, SPD 2
    {"Supirtle", 11, 1, 2, 2, 1, 2, {2, 4}}    // Pound, Shell
};

/*============================================================================
 * FONCTIONS DE CRÉATION
 *============================================================================*/

/**
 * @brief Crée un nouveau Supémon à partir de son ID
 */
Supemon create_supemon(SupemonId id) {
    Supemon supemon;
    memset(&supemon, 0, sizeof(Supemon));
    
    // Vérifie que l'ID est valide
    if (id < 0 || id >= NUM_STARTER_SUPEMONS) {
        id = SUPEMON_SUPMANDER;  // Par défaut
    }
    
    const SupemonTemplate* template = &SUPEMON_TEMPLATES[id];
    
    // Copie le nom
    strncpy(supemon.name, template->name, MAX_NAME_LENGTH - 1);
    supemon.name[MAX_NAME_LENGTH - 1] = '\0';
    supemon.id = id;
    
    // Initialise au niveau 1
    supemon.level = 1;
    supemon.experience = 0;
    
    // Stats de base
    supemon.base_hp = template->hp;
    supemon.base_attack = template->atk;
    supemon.base_defense = template->def;
    supemon.base_evasion = template->eva;
    supemon.base_accuracy = template->acc;
    supemon.base_speed = template->spd;
    
    // Stats actuelles (identiques aux stats de base au niveau 1)
    supemon.hp_max = template->hp;
    supemon.hp = template->hp;
    supemon.attack = template->atk;
    supemon.defense = template->def;
    supemon.evasion = template->eva;
    supemon.accuracy = template->acc;
    supemon.speed = template->spd;
    
    // Copie les capacités
    supemon.num_abilities = 2;
    for (int i = 0; i < 2; i++) {
        int ability_idx = template->ability_indices[i];
        supemon.abilities[i] = BASE_ABILITIES[ability_idx];
    }
    
    return supemon;
}

/**
 * @brief Crée une copie d'un Supémon (pour les combats)
 */
Supemon copy_supemon(const Supemon* original) {
    Supemon copy;
    memcpy(&copy, original, sizeof(Supemon));
    return copy;
}

/**
 * @brief Crée un Supémon sauvage de niveau spécifié
 */
Supemon create_wild_supemon(int level) {
    // Choisit un Supémon aléatoire
    SupemonId id = (SupemonId)random_range(0, NUM_STARTER_SUPEMONS - 1);
    Supemon wild = create_supemon(id);
    
    // Monte au niveau demandé
    while (wild.level < level) {
        level_up(&wild);
    }
    
    // S'assure que le Supémon est à pleine vie
    wild.hp = wild.hp_max;
    
    return wild;
}

/*============================================================================
 * FONCTIONS D'AFFICHAGE
 *============================================================================*/

/**
 * @brief Affiche les informations détaillées d'un Supémon
 */
void print_supemon_details(const Supemon* supemon) {
    if (supemon == NULL) return;
    
    printf("\n=== %s ===\n", supemon->name);
    printf("Niveau: %d\n", supemon->level);
    printf("XP: %d / %d\n", supemon->experience, get_xp_for_next_level(supemon->level));
    
    printf("HP: ");
    print_bar(supemon->hp, supemon->hp_max, 20);
    printf("\n");
    
    printf("\nStatistiques:\n");
    printf("  Attaque:   %d (base: %d)\n", supemon->attack, supemon->base_attack);
    printf("  Defense:   %d (base: %d)\n", supemon->defense, supemon->base_defense);
    printf("  Esquive:   %d (base: %d)\n", supemon->evasion, supemon->base_evasion);
    printf("  Precision: %d (base: %d)\n", supemon->accuracy, supemon->base_accuracy);
    printf("  Vitesse:   %d (base: %d)\n", supemon->speed, supemon->base_speed);
    
    printf("\nCapacites:\n");
    print_supemon_abilities(supemon);
}

/**
 * @brief Affiche un résumé compact d'un Supémon
 */
void print_supemon_summary(const Supemon* supemon) {
    if (supemon == NULL) return;
    
    printf("%s (Niv.%d) - HP: %d/%d", 
           supemon->name, supemon->level, supemon->hp, supemon->hp_max);
    
    if (is_supemon_ko(supemon)) {
        printf(" [KO]");
    }
    printf("\n");
}

/**
 * @brief Affiche les capacités d'un Supémon
 */
void print_supemon_abilities(const Supemon* supemon) {
    if (supemon == NULL) return;
    
    for (int i = 0; i < supemon->num_abilities; i++) {
        const Ability* ability = &supemon->abilities[i];
        printf("  %d. %s - ", i + 1, ability->name);
        
        switch (ability->type) {
            case ABILITY_DAMAGE:
                printf("Degats: %d", ability->value);
                break;
            case ABILITY_BUFF_ATK:
                printf("+%d Attaque", ability->value);
                break;
            case ABILITY_BUFF_DEF:
                printf("+%d Defense", ability->value);
                break;
            case ABILITY_BUFF_EVA:
                printf("+%d Esquive", ability->value);
                break;
            case ABILITY_BUFF_ACC:
                printf("+%d Precision", ability->value);
                break;
            case ABILITY_BUFF_SPD:
                printf("+%d Vitesse", ability->value);
                break;
        }
        printf("\n");
    }
}

/*============================================================================
 * FONCTIONS DE PROGRESSION
 *============================================================================*/

/**
 * @brief Calcule l'XP requise pour atteindre le niveau suivant
 * Niveau 1->2 : 500 XP
 * Chaque niveau suivant : +1000 XP supplémentaires
 */
int get_xp_for_next_level(int current_level) {
    if (current_level < 1) current_level = 1;
    
    // Niveau 1->2: 500
    // Niveau 2->3: 1500
    // Niveau 3->4: 2500
    // etc.
    if (current_level == 1) {
        return 500;
    }
    return 500 + (current_level - 1) * 1000;
}

/**
 * @brief Donne de l'expérience à un Supémon et gère la montée de niveau
 */
int give_experience(Supemon* supemon, int xp) {
    if (supemon == NULL || xp <= 0) return 0;
    
    int levels_gained = 0;
    supemon->experience += xp;
    
    printf("%s gagne %d points d'experience!\n", supemon->name, xp);
    
    // Vérifie les montées de niveau
    int xp_needed = get_xp_for_next_level(supemon->level);
    
    while (supemon->experience >= xp_needed) {
        supemon->experience -= xp_needed;
        level_up(supemon);
        levels_gained++;
        xp_needed = get_xp_for_next_level(supemon->level);
    }
    
    return levels_gained;
}

/**
 * @brief Fait monter un Supémon d'un niveau
 * Toutes les stats augmentent de 30% (arrondi aléatoire)
 */
void level_up(Supemon* supemon) {
    if (supemon == NULL) return;
    
    supemon->level++;
    
    printf("\n*** %s monte au niveau %d! ***\n", supemon->name, supemon->level);
    
    // Recalcule toutes les stats
    recalculate_stats(supemon);
    
    // Soigne le Supémon au passage (bonus de montée de niveau)
    supemon->hp = supemon->hp_max;
}

/**
 * @brief Recalcule les stats d'un Supémon selon son niveau
 * Chaque niveau ajoute 30% des stats de base
 */
void recalculate_stats(Supemon* supemon) {
    if (supemon == NULL) return;
    
    int level = supemon->level;
    
    // Calcul: stat_base * (1 + 0.3 * (niveau - 1))
    // Equivalent: stat_base + stat_base * 0.3 * (niveau - 1)
    double multiplier = 1.0 + 0.3 * (level - 1);
    
    int old_hp_max = supemon->hp_max;
    
    supemon->hp_max = random_round(supemon->base_hp * multiplier);
    supemon->attack = random_round(supemon->base_attack * multiplier);
    supemon->defense = random_round(supemon->base_defense * multiplier);
    supemon->evasion = random_round(supemon->base_evasion * multiplier);
    supemon->accuracy = random_round(supemon->base_accuracy * multiplier);
    supemon->speed = random_round(supemon->base_speed * multiplier);
    
    // Ajuste les HP actuels proportionnellement
    if (old_hp_max > 0) {
        int hp_gain = supemon->hp_max - old_hp_max;
        supemon->hp += hp_gain;
        if (supemon->hp > supemon->hp_max) {
            supemon->hp = supemon->hp_max;
        }
    }
    
    // S'assure que les stats sont au minimum 1
    if (supemon->hp_max < 1) supemon->hp_max = 1;
    if (supemon->attack < 1) supemon->attack = 1;
    if (supemon->defense < 1) supemon->defense = 1;
    if (supemon->evasion < 1) supemon->evasion = 1;
    if (supemon->accuracy < 1) supemon->accuracy = 1;
    if (supemon->speed < 1) supemon->speed = 1;
}

/*============================================================================
 * FONCTIONS DE SOINS
 *============================================================================*/

/**
 * @brief Soigne complètement un Supémon
 */
void heal_supemon(Supemon* supemon) {
    if (supemon == NULL) return;
    supemon->hp = supemon->hp_max;
}

/**
 * @brief Soigne un Supémon d'un certain montant
 */
int heal_supemon_amount(Supemon* supemon, int amount) {
    if (supemon == NULL || amount <= 0) return 0;
    
    int old_hp = supemon->hp;
    supemon->hp += amount;
    
    if (supemon->hp > supemon->hp_max) {
        supemon->hp = supemon->hp_max;
    }
    
    return supemon->hp - old_hp;  // HP effectivement soignés
}

/*============================================================================
 * FONCTIONS UTILITAIRES
 *============================================================================*/

/**
 * @brief Vérifie si un Supémon est KO
 */
bool is_supemon_ko(const Supemon* supemon) {
    if (supemon == NULL) return true;
    return supemon->hp <= 0;
}

/**
 * @brief Obtient le nom d'un type de Supémon
 */
const char* get_supemon_name(SupemonId id) {
    if (id >= 0 && id < NUM_STARTER_SUPEMONS) {
        return SUPEMON_TEMPLATES[id].name;
    }
    return "Inconnu";
}
