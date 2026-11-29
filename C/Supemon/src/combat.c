/**
 * @file combat.c
 * @brief Implémentation du système de combat
 */

#include "combat.h"
#include "supemon.h"
#include "items.h"
#include "player.h"
#include "utils.h"
#include <stdio.h>
#include <string.h>
#include <math.h>

/*============================================================================
 * FONCTIONS D'INITIALISATION
 *============================================================================*/

/**
 * @brief Initialise un combat contre un Supémon sauvage
 */
bool init_combat(GameState* state, Player* player) {
    if (state == NULL || player == NULL) return false;
    
    // Vérifie qu'on a un Supémon en vie
    if (!has_living_supemon(player)) {
        printf("Tous vos Supemons sont KO! Allez au Centre Supemon!\n");
        return false;
    }
    
    // S'assure que le Supémon actif est en vie
    Supemon* active = get_active_supemon(player);
    if (active == NULL || is_supemon_ko(active)) {
        int new_active = find_first_living_supemon(player);
        if (new_active >= 0) {
            player->active_supemon_index = new_active;
            active = get_active_supemon(player);
        } else {
            return false;
        }
    }
    
    // Référence vers le Supémon actif
    state->combat.player_supemon = active;
    
    // Crée un Supémon sauvage du même niveau
    state->combat.enemy_supemon = create_wild_supemon(active->level);
    
    // Initialise les compteurs
    state->combat.items_used = 0;
    state->combat.is_active = true;
    
    // Réinitialise les buffs
    reset_combat_buffs(state);
    
    state->in_combat = true;
    
    clear_screen();
    printf("\n*** UN SUPEMON SAUVAGE APPARAIT! ***\n\n");
    printf("Un %s sauvage (Niv.%d) veut se battre!\n", 
           state->combat.enemy_supemon.name, 
           state->combat.enemy_supemon.level);
    printf("Vous envoyez %s!\n", state->combat.player_supemon->name);
    
    return true;
}

/**
 * @brief Réinitialise les buffs de combat
 */
void reset_combat_buffs(GameState* state) {
    if (state == NULL) return;
    
    state->combat.player_atk_buff = 0;
    state->combat.player_def_buff = 0;
    state->combat.player_eva_buff = 0;
    state->combat.player_acc_buff = 0;
    state->combat.player_spd_buff = 0;
    
    state->combat.enemy_atk_buff = 0;
    state->combat.enemy_def_buff = 0;
    state->combat.enemy_eva_buff = 0;
    state->combat.enemy_acc_buff = 0;
    state->combat.enemy_spd_buff = 0;
}

/*============================================================================
 * FONCTIONS D'AFFICHAGE
 *============================================================================*/

/**
 * @brief Affiche l'état actuel du combat
 */
void print_combat_status(const GameState* state) {
    if (state == NULL || !state->in_combat) return;
    
    print_separator();
    
    // Affiche l'ennemi
    printf("\n[ENNEMI] %s (Niv.%d)\n", 
           state->combat.enemy_supemon.name, 
           state->combat.enemy_supemon.level);
    printf("HP: ");
    print_bar(state->combat.enemy_supemon.hp, 
              state->combat.enemy_supemon.hp_max, 20);
    printf("\n");
    
    printf("\n");
    
    // Affiche le joueur
    printf("[VOUS] %s (Niv.%d)\n", 
           state->combat.player_supemon->name, 
           state->combat.player_supemon->level);
    printf("HP: ");
    print_bar(state->combat.player_supemon->hp, 
              state->combat.player_supemon->hp_max, 20);
    printf("\n");
    
    print_separator();
}

/**
 * @brief Affiche le menu d'actions en combat
 */
void print_combat_menu(void) {
    printf("\nQue voulez-vous faire?\n");
    printf("1. Attaquer\n");
    printf("2. Changer de Supemon\n");
    printf("3. Utiliser un objet\n");
    printf("4. Fuir\n");
    printf("5. Capturer\n");
    printf("\nChoix: ");
}

/*============================================================================
 * FONCTIONS DE COMBAT
 *============================================================================*/

/**
 * @brief Détermine qui attaque en premier
 */
bool player_attacks_first(const GameState* state) {
    if (state == NULL) return true;
    
    int player_speed = state->combat.player_supemon->speed + state->combat.player_spd_buff;
    int enemy_speed = state->combat.enemy_supemon.speed + state->combat.enemy_spd_buff;
    
    if (player_speed > enemy_speed) {
        return true;
    } else if (enemy_speed > player_speed) {
        return false;
    } else {
        // Égalité : aléatoire
        return (random_range(0, 1) == 0);
    }
}

/**
 * @brief Calcule le taux de touche
 * Formule: ACC_Lanceur / (ACC_Lanceur + EVA_Cible) + 0.1
 */
static double calculate_hit_rate(int accuracy, int evasion) {
    if (accuracy + evasion <= 0) return 1.0;
    return (double)accuracy / (accuracy + evasion) + 0.1;
}

/**
 * @brief Calcule les dégâts
 * Formule: ATK_Lanceur × Dégâts_Capacité / DEF_Cible
 */
static int calculate_damage(int attack, int ability_damage, int defense) {
    if (defense <= 0) defense = 1;
    double raw_damage = (double)(attack * ability_damage) / defense;
    return random_round(raw_damage);
}

/**
 * @brief Exécute une attaque d'un Supémon vers un autre
 */
bool execute_attack(Supemon* attacker, Supemon* defender, const Ability* ability,
                   int atk_buff, int def_buff, int acc_buff, int eva_buff) {
    if (attacker == NULL || defender == NULL || ability == NULL) return false;
    
    // Calcule les stats effectives
    int eff_accuracy = attacker->accuracy + acc_buff;
    int eff_evasion = defender->evasion + eva_buff;
    int eff_attack = attacker->attack + atk_buff;
    int eff_defense = defender->defense + def_buff;
    
    // S'assure que les stats sont au minimum 1
    if (eff_accuracy < 1) eff_accuracy = 1;
    if (eff_evasion < 1) eff_evasion = 1;
    if (eff_attack < 1) eff_attack = 1;
    if (eff_defense < 1) eff_defense = 1;
    
    printf("\n%s utilise %s!\n", attacker->name, ability->name);
    
    // Vérifie si l'attaque touche
    double hit_rate = calculate_hit_rate(eff_accuracy, eff_evasion);
    double roll = (double)random_range(0, 100) / 100.0;
    
    if (roll > hit_rate) {
        printf("Mais ca a echoue!\n");
        return false;
    }
    
    // Calcule et applique les dégâts
    int damage = calculate_damage(eff_attack, ability->value, eff_defense);
    if (damage < 1) damage = 1;
    
    defender->hp -= damage;
    if (defender->hp < 0) defender->hp = 0;
    
    printf("%s inflige %d degats a %s!\n", attacker->name, damage, defender->name);
    
    return true;
}

/**
 * @brief Applique un buff de stat
 */
void apply_buff(int* buff, const Ability* ability, const char* supemon_name) {
    if (buff == NULL || ability == NULL) return;
    
    *buff += ability->value;
    
    printf("\n%s utilise %s!\n", supemon_name, ability->name);
    
    switch (ability->type) {
        case ABILITY_BUFF_ATK:
            printf("L'attaque de %s augmente!\n", supemon_name);
            break;
        case ABILITY_BUFF_DEF:
            printf("La defense de %s augmente!\n", supemon_name);
            break;
        case ABILITY_BUFF_EVA:
            printf("L'esquive de %s augmente!\n", supemon_name);
            break;
        case ABILITY_BUFF_ACC:
            printf("La precision de %s augmente!\n", supemon_name);
            break;
        case ABILITY_BUFF_SPD:
            printf("La vitesse de %s augmente!\n", supemon_name);
            break;
        default:
            break;
    }
}

/**
 * @brief L'ennemi joue son tour (IA simple : attaque aléatoire)
 */
void enemy_turn(GameState* state) {
    if (state == NULL || !state->in_combat) return;
    
    Supemon* enemy = &state->combat.enemy_supemon;
    Supemon* player = state->combat.player_supemon;
    
    // Choisit une capacité au hasard
    int ability_idx = random_range(0, enemy->num_abilities - 1);
    const Ability* ability = &enemy->abilities[ability_idx];
    
    if (ability->type == ABILITY_DAMAGE) {
        execute_attack(enemy, player, ability,
                      state->combat.enemy_atk_buff, state->combat.player_def_buff,
                      state->combat.enemy_acc_buff, state->combat.player_eva_buff);
    } else {
        // C'est un buff
        switch (ability->type) {
            case ABILITY_BUFF_ATK:
                apply_buff(&state->combat.enemy_atk_buff, ability, enemy->name);
                break;
            case ABILITY_BUFF_DEF:
                apply_buff(&state->combat.enemy_def_buff, ability, enemy->name);
                break;
            case ABILITY_BUFF_EVA:
                apply_buff(&state->combat.enemy_eva_buff, ability, enemy->name);
                break;
            case ABILITY_BUFF_ACC:
                apply_buff(&state->combat.enemy_acc_buff, ability, enemy->name);
                break;
            case ABILITY_BUFF_SPD:
                apply_buff(&state->combat.enemy_spd_buff, ability, enemy->name);
                break;
            default:
                break;
        }
    }
}

/*============================================================================
 * FONCTIONS D'ACTIONS SPÉCIALES
 *============================================================================*/

/**
 * @brief Tente de fuir le combat
 * Taux = Vitesse_Joueur / (Vitesse_Joueur + Vitesse_Ennemi)
 */
bool attempt_flee(GameState* state) {
    if (state == NULL || !state->in_combat) return false;
    
    int player_speed = state->combat.player_supemon->speed + state->combat.player_spd_buff;
    int enemy_speed = state->combat.enemy_supemon.speed + state->combat.enemy_spd_buff;
    
    double flee_rate = (double)player_speed / (player_speed + enemy_speed);
    double roll = (double)random_range(0, 100) / 100.0;
    
    printf("\nVous tentez de fuir...\n");
    
    if (roll <= flee_rate) {
        printf("Vous avez reussi a fuir!\n");
        return true;
    } else {
        printf("Impossible de fuir!\n");
        return false;
    }
}

/**
 * @brief Tente de capturer le Supémon ennemi
 * Taux = (HP_Max_Ennemi - HP_Ennemi) / HP_Max_Ennemi - 0.5
 */
bool attempt_capture(GameState* state, Player* player) {
    if (state == NULL || player == NULL || !state->in_combat) return false;
    
    Supemon* enemy = &state->combat.enemy_supemon;
    
    // Vérifie qu'il y a de la place
    if (player->num_supemons >= MAX_SUPEMONS) {
        printf("Vous avez deja %d Supemons! Vous ne pouvez pas en capturer plus.\n", 
               MAX_SUPEMONS);
        return false;
    }
    
    double capture_rate = (double)(enemy->hp_max - enemy->hp) / enemy->hp_max - 0.5;
    double roll = (double)random_range(0, 100) / 100.0;
    
    printf("\nVous lancez une Supeball...\n");
    
    // Animation simple
    printf("...");
    for (int i = 0; i < 3; i++) {
        printf("*");
    }
    printf("\n");
    
    if (roll <= capture_rate) {
        printf("Felicitations! Vous avez capture %s!\n", enemy->name);
        
        // Soigne le Supémon capturé
        enemy->hp = enemy->hp_max;
        
        // Ajoute à l'équipe
        add_supemon_to_player(player, enemy);
        
        return true;
    } else {
        printf("Le Supemon s'est echappe de la Supeball!\n");
        return false;
    }
}

/**
 * @brief Utilise un objet en combat
 */
bool use_item_in_combat(GameState* state, Player* player) {
    if (state == NULL || player == NULL || !state->in_combat) return false;
    
    // Vérifie le nombre d'objets utilisés
    if (state->combat.items_used >= MAX_ITEMS_PER_COMBAT) {
        printf("Vous avez deja utilise %d objets ce combat!\n", MAX_ITEMS_PER_COMBAT);
        return false;
    }
    
    // Affiche l'inventaire
    printf("\n=== Utiliser un objet ===\n");
    
    bool has_items = false;
    for (int i = 0; i < NUM_ITEM_TYPES; i++) {
        int qty = get_item_quantity(&player->inventory, (ItemType)i);
        if (qty > 0) {
            ItemInfo info = get_item_info((ItemType)i);
            printf("%d. %s x%d", i + 1, info.name, qty);
            if (info.heal_amount > 0) {
                printf(" (+%d HP)", info.heal_amount);
            }
            if (info.level_gain > 0) {
                printf(" (+%d Niv.)", info.level_gain);
            }
            printf("\n");
            has_items = true;
        }
    }
    
    if (!has_items) {
        printf("Vous n'avez aucun objet!\n");
        return false;
    }
    
    printf("0. Annuler\n");
    printf("\nChoix: ");
    
    int choice = read_menu_choice(0, NUM_ITEM_TYPES);
    
    if (choice <= 0) {
        return false;
    }
    
    ItemType item_type = (ItemType)(choice - 1);
    
    // Vérifie qu'on a l'objet
    if (get_item_quantity(&player->inventory, item_type) <= 0) {
        printf("Vous n'avez pas cet objet!\n");
        return false;
    }
    
    // Utilise l'objet
    ItemInfo info = get_item_info(item_type);
    
    if (info.heal_amount > 0) {
        // C'est une potion
        use_potion(state->combat.player_supemon, item_type);
    } else if (info.level_gain > 0) {
        // C'est un Rare Candy
        use_rare_candy(state->combat.player_supemon);
    }
    
    // Retire l'objet de l'inventaire
    remove_from_inventory(&player->inventory, item_type, 1);
    state->combat.items_used++;
    
    return true;
}

/**
 * @brief Change de Supémon en combat
 */
bool switch_supemon_in_combat(GameState* state, Player* player) {
    if (state == NULL || player == NULL) return false;
    
    printf("\n=== Changer de Supemon ===\n");
    print_player_supemons(player);
    printf("0. Annuler\n");
    printf("\nChoix: ");
    
    int choice = read_menu_choice(0, player->num_supemons);
    
    if (choice <= 0) {
        return false;
    }
    
    int new_index = choice - 1;
    
    // Vérifie que ce n'est pas le même Supémon
    if (new_index == player->active_supemon_index) {
        printf("%s est deja en combat!\n", player->supemons[new_index].name);
        return false;
    }
    
    // Vérifie que le Supémon n'est pas KO
    if (is_supemon_ko(&player->supemons[new_index])) {
        printf("%s est KO et ne peut pas combattre!\n", player->supemons[new_index].name);
        return false;
    }
    
    // Effectue le changement
    printf("%s, reviens!\n", state->combat.player_supemon->name);
    
    player->active_supemon_index = new_index;
    state->combat.player_supemon = get_active_supemon(player);
    
    // Réinitialise les buffs du joueur
    state->combat.player_atk_buff = 0;
    state->combat.player_def_buff = 0;
    state->combat.player_eva_buff = 0;
    state->combat.player_acc_buff = 0;
    state->combat.player_spd_buff = 0;
    
    printf("Go, %s!\n", state->combat.player_supemon->name);
    
    return true;
}

/*============================================================================
 * FONCTION PRINCIPALE DE TOUR
 *============================================================================*/

/**
 * @brief Exécute un tour de combat complet
 */
CombatResult execute_combat_turn(GameState* state, Player* player) {
    if (state == NULL || player == NULL || !state->in_combat) {
        return COMBAT_ONGOING;
    }
    
    print_combat_status(state);
    print_combat_menu();
    
    int choice = read_menu_choice(1, 5);
    
    if (choice == -1) {
        printf("Choix invalide!\n");
        return COMBAT_ONGOING;
    }
    
    bool player_acted = false;
    bool player_turn_skipped = false;  // Pour le changement de Supémon
    
    switch (choice) {
        case 1: {
            // Attaquer
            printf("\nChoisissez une capacite:\n");
            print_supemon_abilities(state->combat.player_supemon);
            printf("0. Annuler\n");
            printf("Choix: ");
            
            int ability_choice = read_menu_choice(0, state->combat.player_supemon->num_abilities);
            
            if (ability_choice <= 0) {
                return COMBAT_ONGOING;
            }
            
            const Ability* ability = &state->combat.player_supemon->abilities[ability_choice - 1];
            
            // Détermine l'ordre d'attaque
            bool player_first = player_attacks_first(state);
            
            if (player_first) {
                // Le joueur attaque en premier
                if (ability->type == ABILITY_DAMAGE) {
                    execute_attack(state->combat.player_supemon, &state->combat.enemy_supemon, 
                                  ability,
                                  state->combat.player_atk_buff, state->combat.enemy_def_buff,
                                  state->combat.player_acc_buff, state->combat.enemy_eva_buff);
                } else {
                    switch (ability->type) {
                        case ABILITY_BUFF_ATK:
                            apply_buff(&state->combat.player_atk_buff, ability, 
                                      state->combat.player_supemon->name);
                            break;
                        case ABILITY_BUFF_DEF:
                            apply_buff(&state->combat.player_def_buff, ability, 
                                      state->combat.player_supemon->name);
                            break;
                        case ABILITY_BUFF_EVA:
                            apply_buff(&state->combat.player_eva_buff, ability, 
                                      state->combat.player_supemon->name);
                            break;
                        case ABILITY_BUFF_ACC:
                            apply_buff(&state->combat.player_acc_buff, ability, 
                                      state->combat.player_supemon->name);
                            break;
                        case ABILITY_BUFF_SPD:
                            apply_buff(&state->combat.player_spd_buff, ability, 
                                      state->combat.player_supemon->name);
                            break;
                        default:
                            break;
                    }
                }
                
                // Vérifie si l'ennemi est KO
                if (is_supemon_ko(&state->combat.enemy_supemon)) {
                    return COMBAT_VICTORY;
                }
                
                // Tour de l'ennemi
                enemy_turn(state);
                
                // Vérifie si le joueur est KO
                if (is_supemon_ko(state->combat.player_supemon)) {
                    // Cherche un autre Supémon
                    int next = find_first_living_supemon(player);
                    if (next < 0) {
                        return COMBAT_DEFEAT;
                    }
                    
                    printf("\n%s est KO!\n", state->combat.player_supemon->name);
                    printf("Choisissez un autre Supemon!\n");
                    
                    if (!switch_supemon_in_combat(state, player)) {
                        // Force le changement
                        player->active_supemon_index = next;
                        state->combat.player_supemon = get_active_supemon(player);
                        printf("Go, %s!\n", state->combat.player_supemon->name);
                    }
                }
            } else {
                // L'ennemi attaque en premier
                enemy_turn(state);
                
                // Vérifie si le joueur est KO
                if (is_supemon_ko(state->combat.player_supemon)) {
                    int next = find_first_living_supemon(player);
                    if (next < 0) {
                        return COMBAT_DEFEAT;
                    }
                    
                    printf("\n%s est KO!\n", state->combat.player_supemon->name);
                    printf("Choisissez un autre Supemon!\n");
                    
                    if (!switch_supemon_in_combat(state, player)) {
                        player->active_supemon_index = next;
                        state->combat.player_supemon = get_active_supemon(player);
                        printf("Go, %s!\n", state->combat.player_supemon->name);
                    }
                    return COMBAT_ONGOING;
                }
                
                // Tour du joueur
                if (ability->type == ABILITY_DAMAGE) {
                    execute_attack(state->combat.player_supemon, &state->combat.enemy_supemon,
                                  ability,
                                  state->combat.player_atk_buff, state->combat.enemy_def_buff,
                                  state->combat.player_acc_buff, state->combat.enemy_eva_buff);
                } else {
                    switch (ability->type) {
                        case ABILITY_BUFF_ATK:
                            apply_buff(&state->combat.player_atk_buff, ability,
                                      state->combat.player_supemon->name);
                            break;
                        case ABILITY_BUFF_DEF:
                            apply_buff(&state->combat.player_def_buff, ability,
                                      state->combat.player_supemon->name);
                            break;
                        case ABILITY_BUFF_EVA:
                            apply_buff(&state->combat.player_eva_buff, ability,
                                      state->combat.player_supemon->name);
                            break;
                        case ABILITY_BUFF_ACC:
                            apply_buff(&state->combat.player_acc_buff, ability,
                                      state->combat.player_supemon->name);
                            break;
                        case ABILITY_BUFF_SPD:
                            apply_buff(&state->combat.player_spd_buff, ability,
                                      state->combat.player_supemon->name);
                            break;
                        default:
                            break;
                    }
                }
                
                if (is_supemon_ko(&state->combat.enemy_supemon)) {
                    return COMBAT_VICTORY;
                }
            }
            
            player_acted = true;
            break;
        }
        
        case 2:
            // Changer de Supémon (passe le tour)
            if (switch_supemon_in_combat(state, player)) {
                player_turn_skipped = true;
                enemy_turn(state);
                
                if (is_supemon_ko(state->combat.player_supemon)) {
                    int next = find_first_living_supemon(player);
                    if (next < 0) {
                        return COMBAT_DEFEAT;
                    }
                    printf("\n%s est KO!\n", state->combat.player_supemon->name);
                    player->active_supemon_index = next;
                    state->combat.player_supemon = get_active_supemon(player);
                    printf("Go, %s!\n", state->combat.player_supemon->name);
                }
            }
            break;
            
        case 3:
            // Utiliser un objet
            if (use_item_in_combat(state, player)) {
                enemy_turn(state);
                
                if (is_supemon_ko(state->combat.player_supemon)) {
                    int next = find_first_living_supemon(player);
                    if (next < 0) {
                        return COMBAT_DEFEAT;
                    }
                    printf("\n%s est KO!\n", state->combat.player_supemon->name);
                    player->active_supemon_index = next;
                    state->combat.player_supemon = get_active_supemon(player);
                    printf("Go, %s!\n", state->combat.player_supemon->name);
                }
            }
            break;
            
        case 4:
            // Fuir
            if (attempt_flee(state)) {
                return COMBAT_FLED;
            }
            // Fuite échouée, l'ennemi attaque
            enemy_turn(state);
            
            if (is_supemon_ko(state->combat.player_supemon)) {
                int next = find_first_living_supemon(player);
                if (next < 0) {
                    return COMBAT_DEFEAT;
                }
                printf("\n%s est KO!\n", state->combat.player_supemon->name);
                player->active_supemon_index = next;
                state->combat.player_supemon = get_active_supemon(player);
                printf("Go, %s!\n", state->combat.player_supemon->name);
            }
            break;
            
        case 5:
            // Capturer
            if (attempt_capture(state, player)) {
                return COMBAT_CAPTURED;
            }
            // Capture échouée, l'ennemi attaque
            enemy_turn(state);
            
            if (is_supemon_ko(state->combat.player_supemon)) {
                int next = find_first_living_supemon(player);
                if (next < 0) {
                    return COMBAT_DEFEAT;
                }
                printf("\n%s est KO!\n", state->combat.player_supemon->name);
                player->active_supemon_index = next;
                state->combat.player_supemon = get_active_supemon(player);
                printf("Go, %s!\n", state->combat.player_supemon->name);
            }
            break;
    }
    
    return COMBAT_ONGOING;
}

/**
 * @brief Termine un combat (victoire ou défaite)
 */
void end_combat(GameState* state, Player* player, CombatResult result) {
    if (state == NULL || player == NULL) return;
    
    print_separator();
    
    switch (result) {
        case COMBAT_VICTORY: {
            printf("\n*** VICTOIRE! ***\n");
            
            // Récompenses
            int coins = random_range(100, 500);
            int xp = random_range(100, 500) * state->combat.enemy_supemon.level;
            
            add_supcoins(player, coins);
            give_experience(state->combat.player_supemon, xp);
            break;
        }
        
        case COMBAT_DEFEAT:
            printf("\n*** DEFAITE... ***\n");
            printf("Tous vos Supemons sont KO!\n");
            printf("Vous ne gagnez rien.\n");
            break;
            
        case COMBAT_FLED:
            printf("\nVous avez fui le combat.\n");
            break;
            
        case COMBAT_CAPTURED:
            printf("\n*** CAPTURE REUSSIE! ***\n");
            // Les récompenses de capture
            int coins = random_range(50, 200);
            add_supcoins(player, coins);
            break;
            
        default:
            break;
    }
    
    state->in_combat = false;
    state->combat.is_active = false;
    
    press_enter_to_continue();
}
