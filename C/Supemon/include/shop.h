/**
 * @file shop.h
 * @brief Système de boutique
 * 
 * Fonctions pour acheter et vendre des objets.
 */

#ifndef SHOP_H
#define SHOP_H

#include "types.h"

/**
 * @brief Ouvre le menu de la boutique
 * @param player Joueur
 */
void open_shop(Player* player);

/**
 * @brief Affiche la liste des objets à acheter
 */
void print_shop_buy_menu(void);

/**
 * @brief Affiche la liste des objets à vendre
 * @param player Joueur
 */
void print_shop_sell_menu(const Player* player);

/**
 * @brief Achète un objet
 * @param player Joueur
 * @param type Type d'objet
 * @param quantity Quantité
 * @return true si l'achat a réussi
 */
bool buy_item(Player* player, ItemType type, int quantity);

/**
 * @brief Vend un objet
 * @param player Joueur
 * @param type Type d'objet
 * @param quantity Quantité
 * @return true si la vente a réussi
 */
bool sell_item(Player* player, ItemType type, int quantity);

#endif // SHOP_H
