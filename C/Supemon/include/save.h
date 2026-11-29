/**
 * @file save.h
 * @brief Système de sauvegarde et chargement
 * 
 * Fonctions pour sauvegarder et charger l'état du jeu.
 */

#ifndef SAVE_H
#define SAVE_H

#include "types.h"

/**
 * @brief Sauvegarde l'état du joueur dans un fichier
 * @param player Joueur à sauvegarder
 * @param filename Nom du fichier (optionnel, utilise SAVE_FILE par défaut)
 * @return true si la sauvegarde a réussi
 */
bool save_game(const Player* player, const char* filename);

/**
 * @brief Charge l'état du joueur depuis un fichier
 * @param player Pointeur vers le joueur à charger
 * @param filename Nom du fichier (optionnel, utilise SAVE_FILE par défaut)
 * @return true si le chargement a réussi
 */
bool load_game(Player* player, const char* filename);

/**
 * @brief Vérifie si un fichier de sauvegarde existe
 * @param filename Nom du fichier (optionnel, utilise SAVE_FILE par défaut)
 * @return true si le fichier existe
 */
bool save_exists(const char* filename);

/**
 * @brief Supprime un fichier de sauvegarde
 * @param filename Nom du fichier (optionnel, utilise SAVE_FILE par défaut)
 * @return true si la suppression a réussi
 */
bool delete_save(const char* filename);

#endif // SAVE_H
