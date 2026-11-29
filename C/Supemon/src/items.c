/**
 * @file items.c
 * @brief Implémentation de la gestion des objets
 */

#include "items.h"
#include "supemon.h"
#include "utils.h"
#include <stdio.h>
#include <string.h>

/*============================================================================
 * DONNÉES STATIQUES - DÉFINITIONS DES OBJETS
 *============================================================================*/

/**
 * @brief Informations de tous les objets du jeu
 */
static const ItemInfo ITEM_INFOS[] = {
    // Potion : +5 HP, 100 Supcoins
    {"Potion", 100, 50, 5, 0},
    
    // Super Potion : +10 HP, 300 Supcoins
    {"Super Potion", 300, 150, 10, 0},
    
    // Rare Candy : +1 niveau, 700 Supcoins
    {"Rare Candy", 700, 350, 0, 1}
};

/*============================================================================
 * FONCTIONS D'INFORMATION
 *============================================================================*/

/**
 * @brief Obtient les informations d'un type d'objet
 */
ItemInfo get_item_info(ItemType type) {
    if (type >= 0 && type < NUM_ITEM_TYPES) {
        return ITEM_INFOS[type];
    }
    // Retourne un objet par défaut en cas d'erreur
    return ITEM_INFOS[0];
}

/**
 * @brief Obtient le nom d'un type d'objet
 */
const char* get_item_name(ItemType type) {
    if (type >= 0 && type < NUM_ITEM_TYPES) {
        return ITEM_INFOS[type].name;
    }
    return "Inconnu";
}

/**
 * @brief Obtient le prix d'achat d'un objet
 */
int get_item_buy_price(ItemType type) {
    if (type >= 0 && type < NUM_ITEM_TYPES) {
        return ITEM_INFOS[type].buy_price;
    }
    return 0;
}

/**
 * @brief Obtient le prix de vente d'un objet
 */
int get_item_sell_price(ItemType type) {
    if (type >= 0 && type < NUM_ITEM_TYPES) {
        return ITEM_INFOS[type].sell_price;
    }
    return 0;
}

/*============================================================================
 * FONCTIONS D'INVENTAIRE
 *============================================================================*/

/**
 * @brief Initialise un inventaire vide
 */
void init_inventory(Inventory* inventory) {
    if (inventory == NULL) return;
    
    for (int i = 0; i < NUM_ITEM_TYPES; i++) {
        inventory->quantities[i] = 0;
    }
}

/**
 * @brief Ajoute des objets à l'inventaire
 */
bool add_to_inventory(Inventory* inventory, ItemType type, int quantity) {
    if (inventory == NULL || quantity <= 0) return false;
    if (type < 0 || type >= NUM_ITEM_TYPES) return false;
    
    // Vérifie la limite maximale
    if (inventory->quantities[type] + quantity > MAX_INVENTORY) {
        inventory->quantities[type] = MAX_INVENTORY;
        return true;  // Ajout partiel
    }
    
    inventory->quantities[type] += quantity;
    return true;
}

/**
 * @brief Retire des objets de l'inventaire
 */
bool remove_from_inventory(Inventory* inventory, ItemType type, int quantity) {
    if (inventory == NULL || quantity <= 0) return false;
    if (type < 0 || type >= NUM_ITEM_TYPES) return false;
    
    // Vérifie qu'on a assez d'objets
    if (inventory->quantities[type] < quantity) {
        return false;
    }
    
    inventory->quantities[type] -= quantity;
    return true;
}

/**
 * @brief Obtient la quantité d'un objet dans l'inventaire
 */
int get_item_quantity(const Inventory* inventory, ItemType type) {
    if (inventory == NULL) return 0;
    if (type < 0 || type >= NUM_ITEM_TYPES) return 0;
    
    return inventory->quantities[type];
}

/**
 * @brief Affiche le contenu de l'inventaire
 */
void print_inventory(const Inventory* inventory) {
    if (inventory == NULL) {
        printf("Inventaire vide.\n");
        return;
    }
    
    printf("\n=== Inventaire ===\n");
    
    bool has_items = false;
    for (int i = 0; i < NUM_ITEM_TYPES; i++) {
        if (inventory->quantities[i] > 0) {
            const ItemInfo info = get_item_info((ItemType)i);
            printf("  %s x%d", info.name, inventory->quantities[i]);
            
            // Affiche l'effet
            if (info.heal_amount > 0) {
                printf(" (+%d HP)", info.heal_amount);
            }
            if (info.level_gain > 0) {
                printf(" (+%d niveau)", info.level_gain);
            }
            printf("\n");
            
            has_items = true;
        }
    }
    
    if (!has_items) {
        printf("  (vide)\n");
    }
}

/*============================================================================
 * FONCTIONS D'UTILISATION
 *============================================================================*/

/**
 * @brief Utilise une potion sur un Supémon
 */
int use_potion(Supemon* supemon, ItemType type) {
    if (supemon == NULL) return 0;
    
    const ItemInfo info = get_item_info(type);
    
    if (info.heal_amount <= 0) {
        return 0;  // Ce n'est pas une potion
    }
    
    int healed = heal_supemon_amount(supemon, info.heal_amount);
    
    if (healed > 0) {
        printf("%s utilise %s!\n", supemon->name, info.name);
        printf("%s recupere %d HP!\n", supemon->name, healed);
    } else {
        printf("%s est deja au maximum de ses HP!\n", supemon->name);
    }
    
    return healed;
}

/**
 * @brief Utilise un Rare Candy sur un Supémon
 */
bool use_rare_candy(Supemon* supemon) {
    if (supemon == NULL) return false;
    
    printf("Utilisation de Rare Candy sur %s!\n", supemon->name);
    level_up(supemon);
    
    return true;
}
