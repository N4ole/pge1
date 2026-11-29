/**
 * @file save.c
 * @brief Implémentation du système de sauvegarde
 */

#include "save.h"
#include "utils.h"
#include <stdio.h>
#include <string.h>

/*============================================================================
 * CONSTANTES
 *============================================================================*/

#define SAVE_MAGIC "SUPEMON_SAVE"
#define SAVE_VERSION 1

/*============================================================================
 * STRUCTURE DE SAUVEGARDE
 *============================================================================*/

/**
 * @brief En-tête du fichier de sauvegarde
 */
typedef struct {
    char magic[16];
    int version;
} SaveHeader;

/*============================================================================
 * FONCTIONS UTILITAIRES
 *============================================================================*/

/**
 * @brief Obtient le nom de fichier à utiliser
 */
static const char* get_filename(const char* filename) {
    if (filename != NULL && strlen(filename) > 0) {
        return filename;
    }
    return SAVE_FILE;
}

/*============================================================================
 * FONCTIONS PRINCIPALES
 *============================================================================*/

/**
 * @brief Vérifie si un fichier de sauvegarde existe
 */
bool save_exists(const char* filename) {
    const char* file = get_filename(filename);
    FILE* f = fopen(file, "rb");
    
    if (f == NULL) {
        return false;
    }
    
    fclose(f);
    return true;
}

/**
 * @brief Sauvegarde l'état du joueur dans un fichier
 */
bool save_game(const Player* player, const char* filename) {
    if (player == NULL) return false;
    
    const char* file = get_filename(filename);
    FILE* f = fopen(file, "wb");
    
    if (f == NULL) {
        printf("Erreur: Impossible d'ouvrir le fichier de sauvegarde!\n");
        return false;
    }
    
    // Écrit l'en-tête
    SaveHeader header;
    memset(&header, 0, sizeof(SaveHeader));
    strncpy(header.magic, SAVE_MAGIC, sizeof(header.magic) - 1);
    header.version = SAVE_VERSION;
    
    if (fwrite(&header, sizeof(SaveHeader), 1, f) != 1) {
        printf("Erreur: Impossible d'ecrire l'en-tete!\n");
        fclose(f);
        return false;
    }
    
    // Écrit les données du joueur
    // 1. Nom du joueur
    if (fwrite(player->name, sizeof(player->name), 1, f) != 1) {
        printf("Erreur: Impossible d'ecrire le nom!\n");
        fclose(f);
        return false;
    }
    
    // 2. Supcoins
    if (fwrite(&player->supcoins, sizeof(int), 1, f) != 1) {
        printf("Erreur: Impossible d'ecrire les Supcoins!\n");
        fclose(f);
        return false;
    }
    
    // 3. Nombre de Supémons
    if (fwrite(&player->num_supemons, sizeof(int), 1, f) != 1) {
        printf("Erreur: Impossible d'ecrire le nombre de Supemons!\n");
        fclose(f);
        return false;
    }
    
    // 4. Index du Supémon actif
    if (fwrite(&player->active_supemon_index, sizeof(int), 1, f) != 1) {
        printf("Erreur: Impossible d'ecrire l'index actif!\n");
        fclose(f);
        return false;
    }
    
    // 5. Liste des Supémons
    for (int i = 0; i < player->num_supemons; i++) {
        if (fwrite(&player->supemons[i], sizeof(Supemon), 1, f) != 1) {
            printf("Erreur: Impossible d'ecrire le Supemon %d!\n", i);
            fclose(f);
            return false;
        }
    }
    
    // 6. Inventaire
    if (fwrite(&player->inventory, sizeof(Inventory), 1, f) != 1) {
        printf("Erreur: Impossible d'ecrire l'inventaire!\n");
        fclose(f);
        return false;
    }
    
    fclose(f);
    printf("Partie sauvegardee avec succes!\n");
    return true;
}

/**
 * @brief Charge l'état du joueur depuis un fichier
 */
bool load_game(Player* player, const char* filename) {
    if (player == NULL) return false;
    
    const char* file = get_filename(filename);
    FILE* f = fopen(file, "rb");
    
    if (f == NULL) {
        printf("Erreur: Aucune sauvegarde trouvee!\n");
        return false;
    }
    
    // Lit l'en-tête
    SaveHeader header;
    if (fread(&header, sizeof(SaveHeader), 1, f) != 1) {
        printf("Erreur: Fichier de sauvegarde corrompu (en-tete)!\n");
        fclose(f);
        return false;
    }
    
    // Vérifie le magic number
    if (strncmp(header.magic, SAVE_MAGIC, strlen(SAVE_MAGIC)) != 0) {
        printf("Erreur: Fichier de sauvegarde invalide!\n");
        fclose(f);
        return false;
    }
    
    // Vérifie la version
    if (header.version != SAVE_VERSION) {
        printf("Erreur: Version de sauvegarde incompatible!\n");
        fclose(f);
        return false;
    }
    
    // Lit les données du joueur
    // 1. Nom du joueur
    if (fread(player->name, sizeof(player->name), 1, f) != 1) {
        printf("Erreur: Fichier corrompu (nom)!\n");
        fclose(f);
        return false;
    }
    
    // 2. Supcoins
    if (fread(&player->supcoins, sizeof(int), 1, f) != 1) {
        printf("Erreur: Fichier corrompu (Supcoins)!\n");
        fclose(f);
        return false;
    }
    
    // 3. Nombre de Supémons
    if (fread(&player->num_supemons, sizeof(int), 1, f) != 1) {
        printf("Erreur: Fichier corrompu (nombre de Supemons)!\n");
        fclose(f);
        return false;
    }
    
    // Validation
    if (player->num_supemons < 0 || player->num_supemons > MAX_SUPEMONS) {
        printf("Erreur: Donnees invalides (nombre de Supemons)!\n");
        fclose(f);
        return false;
    }
    
    // 4. Index du Supémon actif
    if (fread(&player->active_supemon_index, sizeof(int), 1, f) != 1) {
        printf("Erreur: Fichier corrompu (index actif)!\n");
        fclose(f);
        return false;
    }
    
    // 5. Liste des Supémons
    for (int i = 0; i < player->num_supemons; i++) {
        if (fread(&player->supemons[i], sizeof(Supemon), 1, f) != 1) {
            printf("Erreur: Fichier corrompu (Supemon %d)!\n", i);
            fclose(f);
            return false;
        }
    }
    
    // 6. Inventaire
    if (fread(&player->inventory, sizeof(Inventory), 1, f) != 1) {
        printf("Erreur: Fichier corrompu (inventaire)!\n");
        fclose(f);
        return false;
    }
    
    fclose(f);
    printf("Partie chargee avec succes!\n");
    printf("Bienvenue, %s!\n", player->name);
    return true;
}

/**
 * @brief Supprime un fichier de sauvegarde
 */
bool delete_save(const char* filename) {
    const char* file = get_filename(filename);
    
    if (remove(file) == 0) {
        printf("Sauvegarde supprimee.\n");
        return true;
    }
    
    return false;
}
