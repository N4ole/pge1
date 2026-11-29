/**
 * @file game.c
 * @brief Implémentation de la gestion principale du jeu
 */

#include "game.h"
#include "player.h"
#include "supemon.h"
#include "combat.h"
#include "shop.h"
#include "center.h"
#include "save.h"
#include "items.h"
#include "utils.h"
#include <stdio.h>
#include <string.h>

/*============================================================================
 * FONCTIONS D'INITIALISATION
 *============================================================================*/

/**
 * @brief Initialise l'état du jeu
 */
void init_game_state(GameState* state) {
    if (state == NULL) return;
    
    memset(state, 0, sizeof(GameState));
    state->game_running = false;
    state->in_combat = false;
}

/*============================================================================
 * FONCTIONS D'AFFICHAGE
 *============================================================================*/

/**
 * @brief Affiche l'écran titre du jeu
 */
void print_title_screen(void) {
    clear_screen();
    
    printf("\n");
    printf("  ███████╗██╗   ██╗██████╗ ███████╗███╗   ███╗ ██████╗ ███╗   ██╗\n");
    printf("  ██╔════╝██║   ██║██╔══██╗██╔════╝████╗ ████║██╔═══██╗████╗  ██║\n");
    printf("  ███████╗██║   ██║██████╔╝█████╗  ██╔████╔██║██║   ██║██╔██╗ ██║\n");
    printf("  ╚════██║██║   ██║██╔═══╝ ██╔══╝  ██║╚██╔╝██║██║   ██║██║╚██╗██║\n");
    printf("  ███████║╚██████╔╝██║     ███████╗██║ ╚═╝ ██║╚██████╔╝██║ ╚████║\n");
    printf("  ╚══════╝ ╚═════╝ ╚═╝     ╚══════╝╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═══╝\n");
    printf("\n");
    printf("              ~ Le jeu de combat de Supemons ~\n");
    printf("\n");
    print_separator();
}

/**
 * @brief Affiche le menu principal
 */
void print_main_menu(const GameState* state) {
    if (state == NULL) return;
    
    clear_screen();
    print_title("MENU PRINCIPAL");
    
    printf("Dresseur: %s\n", state->player.name);
    printf("Supcoins: %d\n", state->player.supcoins);
    
    Supemon* active = get_active_supemon((Player*)&state->player);
    if (active != NULL) {
        printf("Supemon actif: %s (Niv.%d) - HP: %d/%d\n", 
               active->name, active->level, active->hp, active->hp_max);
    }
    
    printf("\n");
    print_separator();
    printf("\n");
    
    printf("1. Into the wild (Combat)\n");
    printf("2. Shop (Boutique)\n");
    printf("3. Supemon Center (Soins)\n");
    printf("4. Voir mes Supemons\n");
    printf("5. Voir mon inventaire\n");
    printf("6. Quitter\n");
    printf("\nChoix: ");
}

/*============================================================================
 * FONCTIONS DE CRÉATION DE PARTIE
 *============================================================================*/

/**
 * @brief Gère le menu de sélection du Supémon de départ
 */
SupemonId select_starter_supemon(void) {
    clear_screen();
    print_title("CHOISISSEZ VOTRE SUPEMON");
    
    printf("Trois Supemons sont disponibles:\n\n");
    
    // Affiche les 3 Supémons de départ avec leurs stats
    for (int i = 0; i < NUM_STARTER_SUPEMONS; i++) {
        Supemon temp = create_supemon((SupemonId)i);
        
        printf("%d. %s\n", i + 1, temp.name);
        printf("   HP: %d | ATK: %d | DEF: %d | EVA: %d | ACC: %d | SPD: %d\n",
               temp.hp_max, temp.attack, temp.defense, 
               temp.evasion, temp.accuracy, temp.speed);
        printf("   Capacites: ");
        for (int j = 0; j < temp.num_abilities; j++) {
            printf("%s", temp.abilities[j].name);
            if (j < temp.num_abilities - 1) printf(", ");
        }
        printf("\n\n");
    }
    
    printf("Votre choix (1-%d): ", NUM_STARTER_SUPEMONS);
    
    int choice = read_menu_choice(1, NUM_STARTER_SUPEMONS);
    
    if (choice < 1 || choice > NUM_STARTER_SUPEMONS) {
        printf("Choix invalide! Supmander sera votre compagnon.\n");
        return SUPEMON_SUPMANDER;
    }
    
    return (SupemonId)(choice - 1);
}

/**
 * @brief Gère la création d'un nouveau joueur
 */
bool new_game(GameState* state) {
    if (state == NULL) return false;
    
    clear_screen();
    print_title("NOUVELLE PARTIE");
    
    // Demande le nom du joueur
    printf("Entrez votre nom de dresseur: ");
    
    char name[MAX_NAME_LENGTH];
    if (!read_string(name, sizeof(name))) {
        strcpy(name, "Dresseur");
    }
    
    // Sélection du Supémon de départ
    SupemonId starter = select_starter_supemon();
    
    // Crée le joueur
    state->player = create_player(name, starter);
    state->game_running = true;
    
    clear_screen();
    printf("\n");
    printf("Felicitations %s!\n", state->player.name);
    printf("Vous avez choisi %s comme premier Supemon!\n", 
           state->player.supemons[0].name);
    printf("\nVotre aventure commence maintenant!\n");
    printf("Vous recevez 500 Supcoins et 3 Potions pour demarrer.\n");
    
    press_enter_to_continue();
    
    return true;
}

/*============================================================================
 * FONCTIONS D'ACTIONS
 *============================================================================*/

/**
 * @brief Lance un combat contre un Supémon sauvage
 */
void go_into_wild(GameState* state) {
    if (state == NULL) return;
    
    // Vérifie qu'on a un Supémon en vie
    if (!has_living_supemon(&state->player)) {
        printf("Tous vos Supemons sont KO! Allez au Centre Supemon d'abord.\n");
        press_enter_to_continue();
        return;
    }
    
    // Initialise le combat
    if (!init_combat(state, &state->player)) {
        return;
    }
    
    // Boucle de combat
    CombatResult result = COMBAT_ONGOING;
    
    while (result == COMBAT_ONGOING) {
        result = execute_combat_turn(state, &state->player);
    }
    
    // Termine le combat
    end_combat(state, &state->player, result);
}

/**
 * @brief Gère la sortie du jeu
 */
void quit_game(GameState* state) {
    if (state == NULL) return;
    
    clear_screen();
    print_title("QUITTER");
    
    if (confirm("Voulez-vous sauvegarder avant de quitter?")) {
        if (save_game(&state->player, NULL)) {
            printf("Sauvegarde effectuee!\n");
        }
    }
    
    printf("\nMerci d'avoir joue a Supemon!\n");
    printf("A bientot, %s!\n", state->player.name);
    
    state->game_running = false;
}

/*============================================================================
 * BOUCLE PRINCIPALE
 *============================================================================*/

/**
 * @brief Boucle principale du jeu
 */
void game_loop(GameState* state) {
    if (state == NULL || !state->game_running) return;
    
    while (state->game_running) {
        print_main_menu(state);
        
        int choice = read_menu_choice(1, 6);
        
        switch (choice) {
            case 1:
                // Into the wild
                go_into_wild(state);
                break;
                
            case 2:
                // Shop
                open_shop(&state->player);
                break;
                
            case 3:
                // Supemon Center
                open_supemon_center(&state->player);
                break;
                
            case 4:
                // Voir mes Supémons
                clear_screen();
                print_title("MES SUPEMONS");
                
                for (int i = 0; i < state->player.num_supemons; i++) {
                    if (i == state->player.active_supemon_index) {
                        printf("[ACTIF] ");
                    }
                    print_supemon_details(&state->player.supemons[i]);
                    printf("\n");
                }
                
                // Option pour changer le Supémon actif
                if (state->player.num_supemons > 1) {
                    printf("\nChanger le Supemon actif? (numero ou 0 pour annuler): ");
                    int new_active = read_menu_choice(0, state->player.num_supemons);
                    
                    if (new_active > 0) {
                        set_active_supemon(&state->player, new_active - 1);
                    }
                }
                
                press_enter_to_continue();
                break;
                
            case 5:
                // Voir inventaire
                clear_screen();
                print_title("INVENTAIRE");
                print_inventory(&state->player.inventory);
                printf("\nSupcoins: %d\n", state->player.supcoins);
                press_enter_to_continue();
                break;
                
            case 6:
                // Quitter
                quit_game(state);
                break;
                
            default:
                printf("Choix invalide!\n");
                break;
        }
    }
}
