/**
 * @file center.c
 * @brief Implémentation du Centre Supémon
 */

#include "center.h"
#include "player.h"
#include "supemon.h"
#include "utils.h"
#include <stdio.h>

/**
 * @brief Ouvre le menu du Centre Supémon
 */
void open_supemon_center(Player* player) {
    if (player == NULL) return;
    
    clear_screen();
    print_title("CENTRE SUPEMON");
    
    printf("Bienvenue au Centre Supemon!\n");
    printf("Nous pouvons soigner vos Supemons gratuitement.\n\n");
    
    // Affiche l'état actuel des Supémons
    printf("=== Etat de vos Supemons ===\n\n");
    
    for (int i = 0; i < player->num_supemons; i++) {
        Supemon* s = &player->supemons[i];
        printf("%d. %s (Niv.%d) - HP: ", i + 1, s->name, s->level);
        print_bar(s->hp, s->hp_max, 15);
        
        if (is_supemon_ko(s)) {
            printf(" [KO]");
        } else if (s->hp < s->hp_max) {
            printf(" [Blesse]");
        } else {
            printf(" [OK]");
        }
        printf("\n");
    }
    
    printf("\n");
    
    // Vérifie s'il y a quelque chose à soigner
    bool needs_healing = false;
    for (int i = 0; i < player->num_supemons; i++) {
        if (player->supemons[i].hp < player->supemons[i].hp_max) {
            needs_healing = true;
            break;
        }
    }
    
    if (!needs_healing) {
        printf("Tous vos Supemons sont en pleine forme!\n");
    } else {
        if (confirm("Voulez-vous soigner vos Supemons?")) {
            heal_all_supemons(player);
        } else {
            printf("D'accord, revenez quand vous voulez!\n");
        }
    }
    
    press_enter_to_continue();
}
