/**
 * @file utils.c
 * @brief Implémentation des fonctions utilitaires
 */

#include "utils.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <ctype.h>

#ifdef _WIN32
    #include <windows.h>
    #define CLEAR_COMMAND "cls"
#else
    #define CLEAR_COMMAND "clear"
#endif

/**
 * @brief Efface l'écran de la console
 */
void clear_screen(void) {
    system(CLEAR_COMMAND);
}

/**
 * @brief Affiche un message et attend que l'utilisateur appuie sur Entrée
 */
void press_enter_to_continue(void) {
    printf("\n[Appuyez sur Entree pour continuer...]");
    int c;
    while ((c = getchar()) != '\n' && c != EOF);
    getchar();
}

/**
 * @brief Lit une chaîne de caractères de manière sécurisée
 * @param buffer Buffer de destination
 * @param size Taille maximale du buffer
 * @return true si la lecture a réussi, false sinon
 */
bool read_string(char* buffer, int size) {
    if (buffer == NULL || size <= 0) {
        return false;
    }
    
    if (fgets(buffer, size, stdin) == NULL) {
        return false;
    }
    
    // Supprime le retour à la ligne
    size_t len = strlen(buffer);
    if (len > 0 && buffer[len - 1] == '\n') {
        buffer[len - 1] = '\0';
    } else {
        // Vide le buffer si la ligne était trop longue
        int c;
        while ((c = getchar()) != '\n' && c != EOF);
    }
    
    // Vérifie que la chaîne n'est pas vide
    if (strlen(buffer) == 0) {
        return false;
    }
    
    return true;
}

/**
 * @brief Lit un entier de manière sécurisée
 * @param value Pointeur vers la variable de destination
 * @return true si la lecture a réussi, false sinon
 */
bool read_int(int* value) {
    if (value == NULL) {
        return false;
    }
    
    char buffer[32];
    if (!read_string(buffer, sizeof(buffer))) {
        return false;
    }
    
    // Vérifie que tous les caractères sont des chiffres (ou un signe négatif au début)
    int start = 0;
    if (buffer[0] == '-') {
        start = 1;
    }
    
    for (int i = start; buffer[i] != '\0'; i++) {
        if (!isdigit((unsigned char)buffer[i])) {
            return false;
        }
    }
    
    *value = atoi(buffer);
    return true;
}

/**
 * @brief Lit un choix de menu (entier entre min et max)
 * @param min Valeur minimale acceptée
 * @param max Valeur maximale acceptée
 * @return La valeur choisie, ou -1 en cas d'erreur
 */
int read_menu_choice(int min, int max) {
    int choice;
    
    if (!read_int(&choice)) {
        return -1;
    }
    
    if (choice < min || choice > max) {
        return -1;
    }
    
    return choice;
}

/**
 * @brief Génère un nombre aléatoire entre min et max (inclus)
 * @param min Valeur minimale
 * @param max Valeur maximale
 * @return Nombre aléatoire dans l'intervalle [min, max]
 */
int random_range(int min, int max) {
    if (min > max) {
        int temp = min;
        min = max;
        max = temp;
    }
    return min + rand() % (max - min + 1);
}

/**
 * @brief Arrondit une valeur décimale avec 50% de chance sup/inf
 * @param value Valeur à arrondir
 * @return Valeur arrondie
 */
int random_round(double value) {
    int floor_val = (int)value;
    double decimal = value - floor_val;
    
    // Si c'est un entier, on le retourne directement
    if (decimal == 0.0) {
        return floor_val;
    }
    
    // 50% de chance d'arrondir vers le haut ou vers le bas
    if (rand() % 2 == 0) {
        return floor_val;
    } else {
        return floor_val + 1;
    }
}

/**
 * @brief Affiche une barre de progression (HP, XP, etc.)
 * @param current Valeur actuelle
 * @param max Valeur maximale
 * @param width Largeur de la barre en caractères
 */
void print_bar(int current, int max, int width) {
    if (max <= 0) max = 1;
    if (current < 0) current = 0;
    if (current > max) current = max;
    
    int filled = (current * width) / max;
    
    printf("[");
    for (int i = 0; i < width; i++) {
        if (i < filled) {
            printf("#");
        } else {
            printf("-");
        }
    }
    printf("] %d/%d", current, max);
}

/**
 * @brief Affiche un titre encadré
 * @param title Texte du titre
 */
void print_title(const char* title) {
    int len = strlen(title);
    int total_width = len + 4;
    
    printf("\n");
    // Ligne supérieure
    for (int i = 0; i < total_width; i++) printf("=");
    printf("\n");
    
    // Titre centré
    printf("| %s |\n", title);
    
    // Ligne inférieure
    for (int i = 0; i < total_width; i++) printf("=");
    printf("\n\n");
}

/**
 * @brief Affiche un séparateur horizontal
 */
void print_separator(void) {
    printf("----------------------------------------\n");
}

/**
 * @brief Demande une confirmation oui/non
 * @param message Message à afficher
 * @return true si l'utilisateur confirme, false sinon
 */
bool confirm(const char* message) {
    printf("%s (o/n): ", message);
    
    char buffer[16];
    if (!read_string(buffer, sizeof(buffer))) {
        return false;
    }
    
    // Convertit en minuscule
    char c = tolower((unsigned char)buffer[0]);
    
    return (c == 'o' || c == 'y');
}

/**
 * @brief Initialise le générateur de nombres aléatoires
 */
void init_random(void) {
    srand((unsigned int)time(NULL));
}
