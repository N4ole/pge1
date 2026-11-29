/**
 * @file shop.c
 * @brief Implémentation du système de boutique
 */

#include "shop.h"
#include "items.h"
#include "player.h"
#include "utils.h"
#include <stdio.h>

/*============================================================================
 * FONCTIONS D'AFFICHAGE
 *============================================================================*/

/**
 * @brief Affiche la liste des objets à acheter
 */
void print_shop_buy_menu(void) {
    printf("\n=== ACHETER ===\n\n");
    
    for (int i = 0; i < NUM_ITEM_TYPES; i++) {
        ItemInfo info = get_item_info((ItemType)i);
        printf("%d. %-15s - %d Supcoins", i + 1, info.name, info.buy_price);
        
        if (info.heal_amount > 0) {
            printf(" (+%d HP)", info.heal_amount);
        }
        if (info.level_gain > 0) {
            printf(" (+%d niveau)", info.level_gain);
        }
        printf("\n");
    }
    
    printf("\n0. Retour\n");
}

/**
 * @brief Affiche la liste des objets à vendre
 */
void print_shop_sell_menu(const Player* player) {
    if (player == NULL) return;
    
    printf("\n=== VENDRE ===\n\n");
    
    bool has_items = false;
    
    for (int i = 0; i < NUM_ITEM_TYPES; i++) {
        int qty = get_item_quantity(&player->inventory, (ItemType)i);
        if (qty > 0) {
            ItemInfo info = get_item_info((ItemType)i);
            printf("%d. %-15s x%d - %d Supcoins chacun\n", 
                   i + 1, info.name, qty, info.sell_price);
            has_items = true;
        }
    }
    
    if (!has_items) {
        printf("Vous n'avez rien a vendre!\n");
    }
    
    printf("\n0. Retour\n");
}

/*============================================================================
 * FONCTIONS DE TRANSACTION
 *============================================================================*/

/**
 * @brief Achète un objet
 */
bool buy_item(Player* player, ItemType type, int quantity) {
    if (player == NULL || quantity <= 0) return false;
    if (type < 0 || type >= NUM_ITEM_TYPES) return false;
    
    ItemInfo info = get_item_info(type);
    int total_cost = info.buy_price * quantity;
    
    // Vérifie l'argent
    if (player->supcoins < total_cost) {
        printf("Vous n'avez pas assez de Supcoins! (%d/%d)\n", 
               player->supcoins, total_cost);
        return false;
    }
    
    // Effectue l'achat
    player->supcoins -= total_cost;
    add_to_inventory(&player->inventory, type, quantity);
    
    printf("Vous avez achete %d %s pour %d Supcoins!\n", 
           quantity, info.name, total_cost);
    printf("Supcoins restants: %d\n", player->supcoins);
    
    return true;
}

/**
 * @brief Vend un objet
 */
bool sell_item(Player* player, ItemType type, int quantity) {
    if (player == NULL || quantity <= 0) return false;
    if (type < 0 || type >= NUM_ITEM_TYPES) return false;
    
    // Vérifie qu'on a assez d'objets
    int owned = get_item_quantity(&player->inventory, type);
    if (owned < quantity) {
        printf("Vous n'avez pas assez de cet objet! (%d/%d)\n", owned, quantity);
        return false;
    }
    
    ItemInfo info = get_item_info(type);
    int total_gain = info.sell_price * quantity;
    
    // Effectue la vente
    remove_from_inventory(&player->inventory, type, quantity);
    player->supcoins += total_gain;
    
    printf("Vous avez vendu %d %s pour %d Supcoins!\n", 
           quantity, info.name, total_gain);
    printf("Supcoins: %d\n", player->supcoins);
    
    return true;
}

/*============================================================================
 * FONCTION PRINCIPALE DE LA BOUTIQUE
 *============================================================================*/

/**
 * @brief Ouvre le menu de la boutique
 */
void open_shop(Player* player) {
    if (player == NULL) return;
    
    bool in_shop = true;
    
    while (in_shop) {
        clear_screen();
        print_title("BOUTIQUE SUPEMON");
        
        printf("Vos Supcoins: %d\n\n", player->supcoins);
        
        printf("1. Acheter\n");
        printf("2. Vendre\n");
        printf("3. Voir inventaire\n");
        printf("0. Quitter la boutique\n");
        printf("\nChoix: ");
        
        int choice = read_menu_choice(0, 3);
        
        switch (choice) {
            case 0:
                in_shop = false;
                printf("\nMerci de votre visite!\n");
                break;
                
            case 1: {
                // Acheter
                print_shop_buy_menu();
                printf("\nQuel objet voulez-vous acheter? ");
                
                int item_choice = read_menu_choice(0, NUM_ITEM_TYPES);
                
                if (item_choice > 0) {
                    printf("Quantite? ");
                    int quantity;
                    if (read_int(&quantity) && quantity > 0) {
                        buy_item(player, (ItemType)(item_choice - 1), quantity);
                    } else {
                        printf("Quantite invalide!\n");
                    }
                }
                press_enter_to_continue();
                break;
            }
                
            case 2: {
                // Vendre
                print_shop_sell_menu(player);
                printf("\nQuel objet voulez-vous vendre? ");
                
                int item_choice = read_menu_choice(0, NUM_ITEM_TYPES);
                
                if (item_choice > 0) {
                    ItemType type = (ItemType)(item_choice - 1);
                    int owned = get_item_quantity(&player->inventory, type);
                    
                    if (owned > 0) {
                        printf("Quantite? (max %d): ", owned);
                        int quantity;
                        if (read_int(&quantity) && quantity > 0) {
                            sell_item(player, type, quantity);
                        } else {
                            printf("Quantite invalide!\n");
                        }
                    } else {
                        printf("Vous n'avez pas cet objet!\n");
                    }
                }
                press_enter_to_continue();
                break;
            }
                
            case 3:
                // Voir inventaire
                print_inventory(&player->inventory);
                press_enter_to_continue();
                break;
                
            default:
                printf("Choix invalide!\n");
                break;
        }
    }
}
