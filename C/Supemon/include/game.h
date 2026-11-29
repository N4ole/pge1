/**
 * @file game.h
 * @brief Gestion principale du jeu
 * 
 * Fonctions pour le menu principal et la boucle de jeu.
 */

#ifndef GAME_H
#define GAME_H

#include "types.h"

/**
 * @brief Initialise l'état du jeu
 * @param state État du jeu à initialiser
 */
void init_game_state(GameState* state);

/**
 * @brief Affiche l'écran titre du jeu
 */
void print_title_screen(void);

/**
 * @brief Affiche le menu principal
 * @param state État du jeu
 */
void print_main_menu(const GameState* state);

/**
 * @brief Gère la création d'un nouveau joueur
 * @param state État du jeu
 * @return true si le joueur a été créé
 */
bool new_game(GameState* state);

/**
 * @brief Gère le menu de sélection du Supémon de départ
 * @return ID du Supémon choisi
 */
SupemonId select_starter_supemon(void);

/**
 * @brief Lance un combat contre un Supémon sauvage
 * @param state État du jeu
 */
void go_into_wild(GameState* state);

/**
 * @brief Gère la sortie du jeu
 * @param state État du jeu
 */
void quit_game(GameState* state);

/**
 * @brief Boucle principale du jeu
 * @param state État du jeu
 */
void game_loop(GameState* state);

#endif // GAME_H
