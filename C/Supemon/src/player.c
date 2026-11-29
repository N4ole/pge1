/**
 * @file player.c
 * @brief Implémentation de la gestion du joueur
 */

#include "player.h"
#include "supemon.h"
#include "items.h"
#include "utils.h"
#include <stdio.h>
#include <string.h>

/*============================================================================
 * FONCTIONS DE CRÉATION
 *============================================================================*/

/**
 * @brief Crée un nouveau joueur
 */
Player create_player(const char* name, SupemonId starter_id) {
    Player player;
    memset(&player, 0, sizeof(Player));
    
    // Copie le nom
    if (name != NULL && strlen(name) > 0) {
        strncpy(player.name, name, MAX_NAME_LENGTH - 1);
        player.name[MAX_NAME_LENGTH - 1] = '\0';
    } else {
        strcpy(player.name, "Dresseur");
    }
    
    // Initialise les Supémons
    player.num_supemons = 0;
    player.active_supemon_index = 0;
    
    // Ajoute le Supémon de départ
    Supemon starter = create_supemon(starter_id);
    add_supemon_to_player(&player, &starter);
    
    // Argent de départ
    player.supcoins = 500;
    
    // Inventaire vide
    init_inventory(&player.inventory);
    
    // Quelques potions de départ
    add_to_inventory(&player.inventory, ITEM_POTION, 3);
    
    return player;
}

/*============================================================================
 * FONCTIONS D'AFFICHAGE
 *============================================================================*/

/**
 * @brief Affiche les informations du joueur
 */
void print_player_info(const Player* player) {
    if (player == NULL) return;
    
    print_title("PROFIL DU DRESSEUR");
    
    printf("Nom: %s\n", player->name);
    printf("Supcoins: %d\n", player->supcoins);
    printf("Supemons: %d/%d\n", player->num_supemons, MAX_SUPEMONS);
    
    print_separator();
    print_inventory(&player->inventory);
}

/**
 * @brief Affiche la liste des Supémons du joueur
 */
void print_player_supemons(const Player* player) {
    if (player == NULL) return;
    
    printf("\n=== Vos Supemons ===\n");
    
    for (int i = 0; i < player->num_supemons; i++) {
        printf("%d. ", i + 1);
        
        // Marque le Supémon actif
        if (i == player->active_supemon_index) {
            printf("[ACTIF] ");
        }
        
        print_supemon_summary(&player->supemons[i]);
    }
}

/*============================================================================
 * FONCTIONS DE GESTION DES SUPÉMONS
 *============================================================================*/

/**
 * @brief Ajoute un Supémon à l'équipe du joueur
 */
bool add_supemon_to_player(Player* player, const Supemon* supemon) {
    if (player == NULL || supemon == NULL) return false;
    
    // Vérifie qu'il y a de la place
    if (player->num_supemons >= MAX_SUPEMONS) {
        printf("Vous ne pouvez pas avoir plus de %d Supemons!\n", MAX_SUPEMONS);
        return false;
    }
    
    // Copie le Supémon
    player->supemons[player->num_supemons] = *supemon;
    player->num_supemons++;
    
    printf("%s a rejoint votre equipe!\n", supemon->name);
    
    return true;
}

/**
 * @brief Change le Supémon actif du joueur
 */
bool set_active_supemon(Player* player, int index) {
    if (player == NULL) return false;
    
    if (index < 0 || index >= player->num_supemons) {
        printf("Index de Supemon invalide!\n");
        return false;
    }
    
    // Vérifie que le Supémon n'est pas KO
    if (is_supemon_ko(&player->supemons[index])) {
        printf("%s est KO et ne peut pas combattre!\n", player->supemons[index].name);
        return false;
    }
    
    player->active_supemon_index = index;
    printf("%s est maintenant votre Supemon actif!\n", player->supemons[index].name);
    
    return true;
}

/**
 * @brief Obtient le Supémon actif du joueur
 */
Supemon* get_active_supemon(Player* player) {
    if (player == NULL) return NULL;
    
    if (player->num_supemons == 0) return NULL;
    
    if (player->active_supemon_index < 0 || 
        player->active_supemon_index >= player->num_supemons) {
        return NULL;
    }
    
    return &player->supemons[player->active_supemon_index];
}

/*============================================================================
 * FONCTIONS DE GESTION DE L'ARGENT
 *============================================================================*/

/**
 * @brief Ajoute des Supcoins au joueur
 */
void add_supcoins(Player* player, int amount) {
    if (player == NULL || amount <= 0) return;
    
    player->supcoins += amount;
    printf("Vous avez gagne %d Supcoins! (Total: %d)\n", amount, player->supcoins);
}

/**
 * @brief Retire des Supcoins au joueur
 */
bool spend_supcoins(Player* player, int amount) {
    if (player == NULL || amount <= 0) return false;
    
    if (player->supcoins < amount) {
        printf("Vous n'avez pas assez de Supcoins! (%d/%d)\n", player->supcoins, amount);
        return false;
    }
    
    player->supcoins -= amount;
    return true;
}

/*============================================================================
 * FONCTIONS UTILITAIRES
 *============================================================================*/

/**
 * @brief Vérifie si le joueur a au moins un Supémon en vie
 */
bool has_living_supemon(const Player* player) {
    if (player == NULL) return false;
    
    for (int i = 0; i < player->num_supemons; i++) {
        if (!is_supemon_ko(&player->supemons[i])) {
            return true;
        }
    }
    
    return false;
}

/**
 * @brief Trouve le premier Supémon en vie du joueur
 */
int find_first_living_supemon(const Player* player) {
    if (player == NULL) return -1;
    
    for (int i = 0; i < player->num_supemons; i++) {
        if (!is_supemon_ko(&player->supemons[i])) {
            return i;
        }
    }
    
    return -1;
}

/**
 * @brief Soigne tous les Supémons du joueur
 */
void heal_all_supemons(Player* player) {
    if (player == NULL) return;
    
    printf("\nSoins en cours...\n");
    
    for (int i = 0; i < player->num_supemons; i++) {
        int old_hp = player->supemons[i].hp;
        heal_supemon(&player->supemons[i]);
        
        if (old_hp < player->supemons[i].hp_max) {
            printf("  %s: %d -> %d HP\n", 
                   player->supemons[i].name, old_hp, player->supemons[i].hp);
        }
    }
    
    printf("\nTous vos Supemons sont gueris!\n");
}
