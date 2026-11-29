/**
 * @file utils.h
 * @brief Fonctions utilitaires du jeu Supémon
 * 
 * Contient les fonctions d'aide pour l'affichage, la saisie utilisateur,
 * les calculs aléatoires et autres utilitaires.
 */

#ifndef UTILS_H
#define UTILS_H

#include <stdbool.h>

/**
 * @brief Efface l'écran de la console
 */
void clear_screen(void);

/**
 * @brief Affiche un message et attend que l'utilisateur appuie sur Entrée
 */
void press_enter_to_continue(void);

/**
 * @brief Lit une chaîne de caractères de manière sécurisée
 * @param buffer Buffer de destination
 * @param size Taille maximale du buffer
 * @return true si la lecture a réussi, false sinon
 */
bool read_string(char* buffer, int size);

/**
 * @brief Lit un entier de manière sécurisée
 * @param value Pointeur vers la variable de destination
 * @return true si la lecture a réussi, false sinon
 */
bool read_int(int* value);

/**
 * @brief Lit un choix de menu (entier entre min et max)
 * @param min Valeur minimale acceptée
 * @param max Valeur maximale acceptée
 * @return La valeur choisie, ou -1 en cas d'erreur
 */
int read_menu_choice(int min, int max);

/**
 * @brief Génère un nombre aléatoire entre min et max (inclus)
 * @param min Valeur minimale
 * @param max Valeur maximale
 * @return Nombre aléatoire dans l'intervalle [min, max]
 */
int random_range(int min, int max);

/**
 * @brief Arrondit une valeur décimale avec 50% de chance sup/inf
 * @param value Valeur à arrondir
 * @return Valeur arrondie
 */
int random_round(double value);

/**
 * @brief Affiche une barre de progression (HP, XP, etc.)
 * @param current Valeur actuelle
 * @param max Valeur maximale
 * @param width Largeur de la barre en caractères
 */
void print_bar(int current, int max, int width);

/**
 * @brief Affiche un titre encadré
 * @param title Texte du titre
 */
void print_title(const char* title);

/**
 * @brief Affiche un séparateur horizontal
 */
void print_separator(void);

/**
 * @brief Demande une confirmation oui/non
 * @param message Message à afficher
 * @return true si l'utilisateur confirme, false sinon
 */
bool confirm(const char* message);

/**
 * @brief Initialise le générateur de nombres aléatoires
 */
void init_random(void);

#endif // UTILS_H
