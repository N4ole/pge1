/**
 * @file supemon.h
 * @brief Gestion des Supémons
 * 
 * Fonctions pour créer, initialiser, afficher et gérer les Supémons.
 */

#ifndef SUPEMON_H
#define SUPEMON_H

#include "types.h"

/**
 * @brief Crée un nouveau Supémon à partir de son ID
 * @param id Identifiant du type de Supémon
 * @return Supémon initialisé au niveau 1
 */
Supemon create_supemon(SupemonId id);

/**
 * @brief Crée une copie d'un Supémon (pour les combats)
 * @param original Supémon original
 * @return Copie du Supémon
 */
Supemon copy_supemon(const Supemon* original);

/**
 * @brief Crée un Supémon sauvage de niveau spécifié
 * @param level Niveau du Supémon
 * @return Supémon sauvage aléatoire
 */
Supemon create_wild_supemon(int level);

/**
 * @brief Affiche les informations détaillées d'un Supémon
 * @param supemon Supémon à afficher
 */
void print_supemon_details(const Supemon* supemon);

/**
 * @brief Affiche un résumé compact d'un Supémon
 * @param supemon Supémon à afficher
 */
void print_supemon_summary(const Supemon* supemon);

/**
 * @brief Affiche les capacités d'un Supémon
 * @param supemon Supémon dont afficher les capacités
 */
void print_supemon_abilities(const Supemon* supemon);

/**
 * @brief Calcule l'XP requise pour atteindre le niveau suivant
 * @param current_level Niveau actuel
 * @return XP nécessaire pour monter de niveau
 */
int get_xp_for_next_level(int current_level);

/**
 * @brief Donne de l'expérience à un Supémon et gère la montée de niveau
 * @param supemon Supémon recevant l'XP
 * @param xp Quantité d'XP à donner
 * @return Nombre de niveaux gagnés
 */
int give_experience(Supemon* supemon, int xp);

/**
 * @brief Fait monter un Supémon d'un niveau
 * @param supemon Supémon à faire évoluer
 */
void level_up(Supemon* supemon);

/**
 * @brief Soigne complètement un Supémon
 * @param supemon Supémon à soigner
 */
void heal_supemon(Supemon* supemon);

/**
 * @brief Soigne un Supémon d'un certain montant
 * @param supemon Supémon à soigner
 * @param amount Montant de soin
 * @return HP effectivement soignés
 */
int heal_supemon_amount(Supemon* supemon, int amount);

/**
 * @brief Vérifie si un Supémon est KO
 * @param supemon Supémon à vérifier
 * @return true si le Supémon est KO (HP <= 0)
 */
bool is_supemon_ko(const Supemon* supemon);

/**
 * @brief Obtient le nom d'un type de Supémon
 * @param id Identifiant du Supémon
 * @return Nom du Supémon
 */
const char* get_supemon_name(SupemonId id);

/**
 * @brief Recalcule les stats d'un Supémon selon son niveau
 * @param supemon Supémon dont recalculer les stats
 */
void recalculate_stats(Supemon* supemon);

#endif // SUPEMON_H
