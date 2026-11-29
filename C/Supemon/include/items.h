/**
 * @file items.h
 * @brief Gestion des objets du jeu
 * 
 * Fonctions pour manipuler les objets, l'inventaire et les prix.
 */

#ifndef ITEMS_H
#define ITEMS_H

#include "types.h"

/**
 * @brief Obtient les informations d'un type d'objet
 * @param type Type d'objet
 * @return Informations de l'objet
 */
ItemInfo get_item_info(ItemType type);

/**
 * @brief Obtient le nom d'un type d'objet
 * @param type Type d'objet
 * @return Nom de l'objet
 */
const char* get_item_name(ItemType type);

/**
 * @brief Obtient le prix d'achat d'un objet
 * @param type Type d'objet
 * @return Prix d'achat en Supcoins
 */
int get_item_buy_price(ItemType type);

/**
 * @brief Obtient le prix de vente d'un objet
 * @param type Type d'objet
 * @return Prix de vente en Supcoins
 */
int get_item_sell_price(ItemType type);

/**
 * @brief Initialise un inventaire vide
 * @param inventory Inventaire à initialiser
 */
void init_inventory(Inventory* inventory);

/**
 * @brief Ajoute des objets à l'inventaire
 * @param inventory Inventaire à modifier
 * @param type Type d'objet
 * @param quantity Quantité à ajouter
 * @return true si l'ajout a réussi
 */
bool add_to_inventory(Inventory* inventory, ItemType type, int quantity);

/**
 * @brief Retire des objets de l'inventaire
 * @param inventory Inventaire à modifier
 * @param type Type d'objet
 * @param quantity Quantité à retirer
 * @return true si le retrait a réussi
 */
bool remove_from_inventory(Inventory* inventory, ItemType type, int quantity);

/**
 * @brief Obtient la quantité d'un objet dans l'inventaire
 * @param inventory Inventaire à consulter
 * @param type Type d'objet
 * @return Quantité possédée
 */
int get_item_quantity(const Inventory* inventory, ItemType type);

/**
 * @brief Affiche le contenu de l'inventaire
 * @param inventory Inventaire à afficher
 */
void print_inventory(const Inventory* inventory);

/**
 * @brief Utilise une potion sur un Supémon
 * @param supemon Supémon cible
 * @param type Type de potion (ITEM_POTION ou ITEM_SUPER_POTION)
 * @return HP soignés
 */
int use_potion(Supemon* supemon, ItemType type);

/**
 * @brief Utilise un Rare Candy sur un Supémon
 * @param supemon Supémon cible
 * @return true si utilisé avec succès
 */
bool use_rare_candy(Supemon* supemon);

#endif // ITEMS_H
