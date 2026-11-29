/**
 * @file types.h
 * @brief Définitions des structures de données du jeu Supémon
 * 
 * Ce fichier contient toutes les structures de données principales utilisées
 * dans le jeu : Capacités, Supémons, Objets, Joueur et état du jeu.
 */

#ifndef TYPES_H
#define TYPES_H

#include <stdbool.h>

/*============================================================================
 * CONSTANTES GLOBALES
 *============================================================================*/

#define MAX_NAME_LENGTH 50          // Longueur maximale d'un nom
#define MAX_SUPEMONS 6              // Nombre maximum de Supémons par joueur
#define MAX_ABILITIES 4             // Nombre maximum de capacités par Supémon
#define MAX_INVENTORY 99            // Quantité maximale d'un objet
#define MAX_ITEMS_PER_COMBAT 4      // Nombre maximum d'objets utilisables par combat
#define NUM_ITEM_TYPES 3            // Nombre de types d'objets différents
#define NUM_STARTER_SUPEMONS 3      // Nombre de Supémons de départ

#define SAVE_FILE "supemon_save.dat"  // Nom du fichier de sauvegarde

/*============================================================================
 * ÉNUMÉRATIONS
 *============================================================================*/

/**
 * @brief Types de capacités disponibles
 */
typedef enum {
    ABILITY_DAMAGE,     // Capacité infligeant des dégâts
    ABILITY_BUFF_ATK,   // Augmente l'attaque
    ABILITY_BUFF_DEF,   // Augmente la défense
    ABILITY_BUFF_EVA,   // Augmente l'esquive
    ABILITY_BUFF_ACC,   // Augmente la précision
    ABILITY_BUFF_SPD    // Augmente la vitesse
} AbilityType;

/**
 * @brief Types d'objets disponibles
 */
typedef enum {
    ITEM_POTION = 0,        // Potion : +5 HP
    ITEM_SUPER_POTION = 1,  // Super Potion : +10 HP
    ITEM_RARE_CANDY = 2     // Rare Candy : +1 niveau
} ItemType;

/**
 * @brief Identifiants des Supémons de base
 */
typedef enum {
    SUPEMON_SUPMANDER = 0,
    SUPEMON_SUPASAUR = 1,
    SUPEMON_SUPIRTLE = 2
} SupemonId;

/**
 * @brief Résultat d'un combat
 */
typedef enum {
    COMBAT_ONGOING,     // Combat en cours
    COMBAT_VICTORY,     // Victoire du joueur
    COMBAT_DEFEAT,      // Défaite du joueur
    COMBAT_FLED,        // Fuite réussie
    COMBAT_CAPTURED     // Supémon capturé
} CombatResult;

/*============================================================================
 * STRUCTURES DE DONNÉES
 *============================================================================*/

/**
 * @brief Structure représentant une capacité (attaque ou buff)
 */
typedef struct {
    char name[MAX_NAME_LENGTH];     // Nom de la capacité
    AbilityType type;               // Type de la capacité
    int value;                      // Valeur (dégâts ou bonus de stat)
} Ability;

/**
 * @brief Structure représentant un Supémon
 */
typedef struct {
    char name[MAX_NAME_LENGTH];     // Nom du Supémon
    SupemonId id;                   // Identifiant unique du type
    
    // Statistiques actuelles (modifiées par niveau et buffs combat)
    int level;                      // Niveau actuel
    int experience;                 // Points d'expérience
    int hp;                         // Points de vie actuels
    int hp_max;                     // Points de vie maximum
    int attack;                     // Attaque actuelle
    int defense;                    // Défense actuelle
    int evasion;                    // Esquive actuelle
    int accuracy;                   // Précision actuelle
    int speed;                      // Vitesse actuelle
    
    // Statistiques de base (niveau 1, utilisées pour le calcul de niveau)
    int base_hp;
    int base_attack;
    int base_defense;
    int base_evasion;
    int base_accuracy;
    int base_speed;
    
    // Capacités
    Ability abilities[MAX_ABILITIES];
    int num_abilities;              // Nombre de capacités apprises
} Supemon;

/**
 * @brief Structure représentant l'inventaire du joueur
 */
typedef struct {
    int quantities[NUM_ITEM_TYPES]; // Quantité de chaque type d'objet
} Inventory;

/**
 * @brief Structure représentant le joueur
 */
typedef struct {
    char name[MAX_NAME_LENGTH];         // Nom du joueur
    Supemon supemons[MAX_SUPEMONS];     // Liste des Supémons
    int num_supemons;                   // Nombre de Supémons possédés
    int active_supemon_index;           // Index du Supémon actif en combat
    int supcoins;                       // Monnaie du joueur
    Inventory inventory;                // Inventaire d'objets
} Player;

/**
 * @brief Structure contenant les informations d'un objet (pour le shop)
 */
typedef struct {
    char name[MAX_NAME_LENGTH];     // Nom de l'objet
    int buy_price;                  // Prix d'achat
    int sell_price;                 // Prix de vente
    int heal_amount;                // Quantité de soin (pour potions)
    int level_gain;                 // Niveaux gagnés (pour Rare Candy)
} ItemInfo;

/**
 * @brief Structure représentant l'état du combat
 */
typedef struct {
    Supemon* player_supemon;        // Supémon actif du joueur
    Supemon enemy_supemon;          // Supémon ennemi (copie)
    int items_used;                 // Nombre d'objets utilisés ce combat
    bool is_active;                 // Combat en cours ou non
    
    // Buffs temporaires (réinitialisés à chaque combat)
    int player_atk_buff;
    int player_def_buff;
    int player_eva_buff;
    int player_acc_buff;
    int player_spd_buff;
    
    int enemy_atk_buff;
    int enemy_def_buff;
    int enemy_eva_buff;
    int enemy_acc_buff;
    int enemy_spd_buff;
} CombatState;

/**
 * @brief Structure principale de l'état du jeu
 */
typedef struct {
    Player player;                  // Données du joueur
    CombatState combat;             // État du combat actuel
    bool game_running;              // Jeu en cours
    bool in_combat;                 // En combat
} GameState;

#endif // TYPES_H
