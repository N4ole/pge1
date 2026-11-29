/**
 * @file combat.h
 * @brief Système de combat
 * 
 * Fonctions pour gérer les combats au tour par tour.
 */

#ifndef COMBAT_H
#define COMBAT_H

#include "types.h"

/**
 * @brief Initialise un combat contre un Supémon sauvage
 * @param state État du jeu
 * @param player Joueur
 * @return true si le combat a été initialisé
 */
bool init_combat(GameState* state, Player* player);

/**
 * @brief Exécute un tour de combat complet
 * @param state État du jeu
 * @param player Joueur
 * @return Résultat du combat après ce tour
 */
CombatResult execute_combat_turn(GameState* state, Player* player);

/**
 * @brief Affiche l'état actuel du combat
 * @param state État du jeu
 */
void print_combat_status(const GameState* state);

/**
 * @brief Affiche le menu d'actions en combat
 */
void print_combat_menu(void);

/**
 * @brief Exécute une attaque d'un Supémon vers un autre
 * @param attacker Supémon attaquant
 * @param defender Supémon défenseur
 * @param ability Capacité utilisée
 * @param atk_buff Buff d'attaque
 * @param def_buff Buff de défense
 * @param acc_buff Buff de précision
 * @param eva_buff Buff d'esquive
 * @return true si l'attaque a touché
 */
bool execute_attack(Supemon* attacker, Supemon* defender, const Ability* ability,
                   int atk_buff, int def_buff, int acc_buff, int eva_buff);

/**
 * @brief Applique un buff de stat
 * @param buff Pointeur vers le buff à modifier
 * @param ability Capacité de buff
 * @param supemon_name Nom du Supémon pour l'affichage
 */
void apply_buff(int* buff, const Ability* ability, const char* supemon_name);

/**
 * @brief Tente de fuir le combat
 * @param state État du jeu
 * @return true si la fuite réussit
 */
bool attempt_flee(GameState* state);

/**
 * @brief Tente de capturer le Supémon ennemi
 * @param state État du jeu
 * @param player Joueur
 * @return true si la capture réussit
 */
bool attempt_capture(GameState* state, Player* player);

/**
 * @brief Termine un combat (victoire ou défaite)
 * @param state État du jeu
 * @param player Joueur
 * @param result Résultat du combat
 */
void end_combat(GameState* state, Player* player, CombatResult result);

/**
 * @brief Utilise un objet en combat
 * @param state État du jeu
 * @param player Joueur
 * @return true si un objet a été utilisé
 */
bool use_item_in_combat(GameState* state, Player* player);

/**
 * @brief Change de Supémon en combat
 * @param state État du jeu
 * @param player Joueur
 * @return true si le changement a été effectué
 */
bool switch_supemon_in_combat(GameState* state, Player* player);

/**
 * @brief L'ennemi joue son tour
 * @param state État du jeu
 */
void enemy_turn(GameState* state);

/**
 * @brief Détermine qui attaque en premier
 * @param state État du jeu
 * @return true si le joueur attaque en premier
 */
bool player_attacks_first(const GameState* state);

/**
 * @brief Réinitialise les buffs de combat
 * @param state État du jeu
 */
void reset_combat_buffs(GameState* state);

#endif // COMBAT_H
