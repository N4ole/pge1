/**
 * @file player.h
 * @brief Gestion du joueur
 * 
 * Fonctions pour créer, gérer et afficher les données du joueur.
 */

#ifndef PLAYER_H
#define PLAYER_H

#include "types.h"

/**
 * @brief Crée un nouveau joueur
 * @param name Nom du joueur
 * @param starter_id ID du Supémon de départ
 * @return Joueur initialisé
 */
Player create_player(const char* name, SupemonId starter_id);

/**
 * @brief Affiche les informations du joueur
 * @param player Joueur à afficher
 */
void print_player_info(const Player* player);

/**
 * @brief Affiche la liste des Supémons du joueur
 * @param player Joueur
 */
void print_player_supemons(const Player* player);

/**
 * @brief Ajoute un Supémon à l'équipe du joueur
 * @param player Joueur
 * @param supemon Supémon à ajouter
 * @return true si l'ajout a réussi
 */
bool add_supemon_to_player(Player* player, const Supemon* supemon);

/**
 * @brief Change le Supémon actif du joueur
 * @param player Joueur
 * @param index Index du nouveau Supémon actif
 * @return true si le changement a réussi
 */
bool set_active_supemon(Player* player, int index);

/**
 * @brief Obtient le Supémon actif du joueur
 * @param player Joueur
 * @return Pointeur vers le Supémon actif, ou NULL si aucun
 */
Supemon* get_active_supemon(Player* player);

/**
 * @brief Ajoute des Supcoins au joueur
 * @param player Joueur
 * @param amount Montant à ajouter
 */
void add_supcoins(Player* player, int amount);

/**
 * @brief Retire des Supcoins au joueur
 * @param player Joueur
 * @param amount Montant à retirer
 * @return true si le retrait a réussi
 */
bool spend_supcoins(Player* player, int amount);

/**
 * @brief Vérifie si le joueur a au moins un Supémon en vie
 * @param player Joueur
 * @return true si au moins un Supémon est en vie
 */
bool has_living_supemon(const Player* player);

/**
 * @brief Trouve le premier Supémon en vie du joueur
 * @param player Joueur
 * @return Index du premier Supémon en vie, ou -1 si aucun
 */
int find_first_living_supemon(const Player* player);

/**
 * @brief Soigne tous les Supémons du joueur
 * @param player Joueur
 */
void heal_all_supemons(Player* player);

#endif // PLAYER_H
