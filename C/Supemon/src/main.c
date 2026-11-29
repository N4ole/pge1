/**
 * @file main.c
 * @brief Point d'entrée du jeu Supémon
 * 
 * Programme principal qui initialise le jeu et lance la boucle de jeu.
 * 
 * @author Supémon Team
 * @version 1.0
 * @date 2026
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <locale.h>

#include "types.h"
#include "utils.h"
#include "game.h"
#include "save.h"
#include "player.h"

/**
 * @brief Affiche le menu de démarrage
 * @return Choix de l'utilisateur (1: Nouvelle partie, 2: Charger, 3: Quitter)
 */
static int show_start_menu(void) {
    print_title_screen();
    
    printf("\n");
    printf("1. Nouvelle partie\n");
    
    if (save_exists(NULL)) {
        printf("2. Charger la sauvegarde\n");
    } else {
        printf("2. (Pas de sauvegarde)\n");
    }
    
    printf("3. Quitter\n");
    printf("\nChoix: ");
    
    return read_menu_choice(1, 3);
}

/**
 * @brief Point d'entrée principal du programme
 * @return Code de retour (0 = succès)
 */
int main(void) {
    // Configure la locale pour le support des caractères spéciaux
    setlocale(LC_ALL, "");
    
    // Initialise le générateur de nombres aléatoires
    init_random();
    
    // Crée l'état du jeu
    GameState state;
    init_game_state(&state);
    
    bool should_quit = false;
    
    while (!should_quit) {
        int choice = show_start_menu();
        
        switch (choice) {
            case 1:
                // Nouvelle partie
                if (new_game(&state)) {
                    game_loop(&state);
                }
                break;
                
            case 2:
                // Charger sauvegarde
                if (save_exists(NULL)) {
                    if (load_game(&state.player, NULL)) {
                        state.game_running = true;
                        press_enter_to_continue();
                        game_loop(&state);
                    } else {
                        printf("Erreur lors du chargement!\n");
                        press_enter_to_continue();
                    }
                } else {
                    printf("Aucune sauvegarde trouvee!\n");
                    press_enter_to_continue();
                }
                break;
                
            case 3:
                // Quitter
                should_quit = true;
                break;
                
            default:
                printf("Choix invalide!\n");
                break;
        }
    }
    
    clear_screen();
    printf("\nMerci d'avoir joue a Supemon!\n");
    printf("A bientot!\n\n");
    
    return 0;
}
