# ============================================================================
# Makefile pour Supémon
# Jeu CLI de combat de Supémons en C
# ============================================================================

# Compilateur et options
CC = gcc
CFLAGS = -Wall -Wextra -std=c99 -I$(INC_DIR)
LDFLAGS = -lm

# Mode debug (décommenter pour activer)
# CFLAGS += -g -DDEBUG

# Mode release (optimisations)
CFLAGS += -O2

# Répertoires
SRC_DIR = src
INC_DIR = include
OBJ_DIR = obj
BIN_DIR = bin

# Nom de l'exécutable
TARGET = $(BIN_DIR)/supemon

# Fichiers sources et objets
SOURCES = $(wildcard $(SRC_DIR)/*.c)
OBJECTS = $(patsubst $(SRC_DIR)/%.c,$(OBJ_DIR)/%.o,$(SOURCES))

# Détection du système d'exploitation
ifeq ($(OS),Windows_NT)
    TARGET = $(BIN_DIR)/supemon.exe
    MKDIR = if not exist $(subst /,\,$1) mkdir $(subst /,\,$1)
    RM = del /Q
    RMDIR = rmdir /S /Q
    PATHSEP = \\
else
    MKDIR = mkdir -p $1
    RM = rm -f
    RMDIR = rm -rf
    PATHSEP = /
endif

# ============================================================================
# Règles principales
# ============================================================================

# Règle par défaut
all: directories $(TARGET)

# Création des répertoires
directories:
	@$(call MKDIR,$(OBJ_DIR))
	@$(call MKDIR,$(BIN_DIR))

# Lien de l'exécutable
$(TARGET): $(OBJECTS)
	@echo Linking $(TARGET)...
	$(CC) $(OBJECTS) -o $(TARGET) $(LDFLAGS)
	@echo Build complete!

# Compilation des fichiers objets
$(OBJ_DIR)/%.o: $(SRC_DIR)/%.c
	@echo Compiling $<...
	$(CC) $(CFLAGS) -c $< -o $@

# ============================================================================
# Règles de nettoyage
# ============================================================================

# Nettoie les fichiers objets
clean:
ifeq ($(OS),Windows_NT)
	@if exist $(OBJ_DIR) $(RMDIR) $(OBJ_DIR)
else
	$(RMDIR) $(OBJ_DIR)
endif
	@echo Cleaned object files.

# Nettoie tout (objets + exécutable)
cleanall: clean
ifeq ($(OS),Windows_NT)
	@if exist $(BIN_DIR) $(RMDIR) $(BIN_DIR)
else
	$(RMDIR) $(BIN_DIR)
endif
	@echo Cleaned all build files.

# ============================================================================
# Règles utilitaires
# ============================================================================

# Exécute le jeu
run: all
	$(TARGET)

# Recompile tout
rebuild: cleanall all

# Affiche l'aide
help:
	@echo.
	@echo === Makefile Supemon ===
	@echo.
	@echo Cibles disponibles:
	@echo   all      - Compile le projet (defaut)
	@echo   clean    - Supprime les fichiers objets
	@echo   cleanall - Supprime tous les fichiers generes
	@echo   run      - Compile et execute le jeu
	@echo   rebuild  - Recompile tout depuis zero
	@echo   help     - Affiche cette aide
	@echo.

# ============================================================================
# Dépendances des headers
# ============================================================================

$(OBJ_DIR)/main.o: $(SRC_DIR)/main.c $(INC_DIR)/types.h $(INC_DIR)/utils.h $(INC_DIR)/game.h $(INC_DIR)/save.h $(INC_DIR)/player.h
$(OBJ_DIR)/utils.o: $(SRC_DIR)/utils.c $(INC_DIR)/utils.h
$(OBJ_DIR)/supemon.o: $(SRC_DIR)/supemon.c $(INC_DIR)/supemon.h $(INC_DIR)/types.h $(INC_DIR)/utils.h
$(OBJ_DIR)/items.o: $(SRC_DIR)/items.c $(INC_DIR)/items.h $(INC_DIR)/types.h $(INC_DIR)/supemon.h $(INC_DIR)/utils.h
$(OBJ_DIR)/player.o: $(SRC_DIR)/player.c $(INC_DIR)/player.h $(INC_DIR)/types.h $(INC_DIR)/supemon.h $(INC_DIR)/items.h $(INC_DIR)/utils.h
$(OBJ_DIR)/combat.o: $(SRC_DIR)/combat.c $(INC_DIR)/combat.h $(INC_DIR)/types.h $(INC_DIR)/supemon.h $(INC_DIR)/items.h $(INC_DIR)/player.h $(INC_DIR)/utils.h
$(OBJ_DIR)/shop.o: $(SRC_DIR)/shop.c $(INC_DIR)/shop.h $(INC_DIR)/types.h $(INC_DIR)/items.h $(INC_DIR)/player.h $(INC_DIR)/utils.h
$(OBJ_DIR)/center.o: $(SRC_DIR)/center.c $(INC_DIR)/center.h $(INC_DIR)/types.h $(INC_DIR)/player.h $(INC_DIR)/supemon.h $(INC_DIR)/utils.h
$(OBJ_DIR)/save.o: $(SRC_DIR)/save.c $(INC_DIR)/save.h $(INC_DIR)/types.h $(INC_DIR)/utils.h
$(OBJ_DIR)/game.o: $(SRC_DIR)/game.c $(INC_DIR)/game.h $(INC_DIR)/types.h $(INC_DIR)/player.h $(INC_DIR)/supemon.h $(INC_DIR)/combat.h $(INC_DIR)/shop.h $(INC_DIR)/center.h $(INC_DIR)/save.h $(INC_DIR)/items.h $(INC_DIR)/utils.h

.PHONY: all directories clean cleanall run rebuild help
