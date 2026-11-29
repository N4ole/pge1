
-- PARTIE 2.2 - NEWWORLD 


-- Supprimer la base si elle existe pour éviter d'erreurs
DROP DATABASE IF EXISTS newworld;

-- Créer NewWorld
CREATE DATABASE newworld CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE newworld;


-- Créer les tables 


CREATE TABLE country (
    Code CHAR(3) PRIMARY KEY COMMENT 'Code ISO du pays',
    Name CHAR(52) NOT NULL COMMENT 'Nom du pays',
    Continent ENUM('Asia','Europe','North America','Africa','Oceania','Antarctica','South America') NOT NULL,
    Region CHAR(26) NOT NULL COMMENT 'Région géographique',
    SurfaceArea DECIMAL(10,2) NOT NULL COMMENT 'Superficie en km²',
    IndepYear SMALLINT COMMENT 'Année d''indépendance',
    Population INT NOT NULL COMMENT 'Population totale',
    LifeExpectancy DECIMAL(3,1) COMMENT 'Espérance de vie',
    GNP DECIMAL(10,2) COMMENT 'PNB',
    GNPOld DECIMAL(10,2) COMMENT 'Ancien PNB',
    LocalName CHAR(45) NOT NULL COMMENT 'Nom local',
    GovernmentForm CHAR(45) NOT NULL COMMENT 'Forme de gouvernement',
    HeadOfState CHAR(60) COMMENT 'Chef d''État',
    Capital INT COMMENT 'ID de la capitale (FK vers city)',
    Code2 CHAR(2) NOT NULL COMMENT 'Code ISO-2',
    

    INDEX idx_name (Name),
    INDEX idx_continent (Continent),
    INDEX idx_region (Region),
    INDEX idx_population (Population),
    INDEX idx_capital (Capital),
    INDEX idx_gnp (GNP)
) ENGINE=InnoDB COMMENT='Table principale : tous les pays du monde';


INSERT INTO country SELECT * FROM world.country;





-- TABLE : CITY 

CREATE TABLE city (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    Name CHAR(35) NOT NULL,
    CountryCode CHAR(3) NOT NULL COMMENT 'FK vers country',
    District CHAR(20) NOT NULL,
    Population INT NOT NULL,
    
    INDEX idx_name (Name),
    INDEX idx_country (CountryCode),
    INDEX idx_population (Population),
    INDEX idx_district (District),
    

    CONSTRAINT fk_city_country 
        FOREIGN KEY (CountryCode) 
        REFERENCES country(Code) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
) ENGINE=InnoDB COMMENT='Villes rattachées aux pays';

-- Copier les données
INSERT INTO city SELECT * FROM world.city;


-- TABLE : COUNTRYLANGUAGE 

CREATE TABLE countrylanguage (
    CountryCode CHAR(3) NOT NULL COMMENT 'FK vers country',
    Language CHAR(30) NOT NULL,
    IsOfficial ENUM('T','F') NOT NULL DEFAULT 'F',
    Percentage DECIMAL(4,1) NOT NULL,
    
    PRIMARY KEY (CountryCode, Language),
    INDEX idx_language (Language),
    INDEX idx_official (IsOfficial),
    INDEX idx_percentage (Percentage),
    

    CONSTRAINT fk_countrylang_country 
        FOREIGN KEY (CountryCode) 
        REFERENCES country(Code) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
) ENGINE=InnoDB COMMENT='Langues parlées dans les pays';


INSERT INTO countrylanguage SELECT * FROM world.countrylanguage;



ALTER TABLE country 
    ADD CONSTRAINT fk_country_capital 
    FOREIGN KEY (Capital) 
    REFERENCES city(ID) 
    ON DELETE SET NULL 
    ON UPDATE CASCADE;


--  ENRICHIR COUNTRY avec colonnes JEU


ALTER TABLE country
    
    ADD COLUMN richesse_naturelle INT DEFAULT 100 COMMENT 'Richesse en ressources naturelles',
    ADD COLUMN niveau_technologique INT DEFAULT 50 COMMENT 'Niveau technologique (0-100)',
    ADD COLUMN stabilite_politique INT DEFAULT 75 COMMENT 'Stabilité politique (0-100)',
    
    
    ADD COLUMN puissance_militaire_base INT DEFAULT 100 COMMENT 'Force militaire de base',
    ADD COLUMN capacite_production INT DEFAULT 50 COMMENT 'Capacité de production militaire',
    
    
    ADD COLUMN disponible_jeu BOOLEAN DEFAULT TRUE COMMENT 'Pays jouable dans le jeu',
    ADD COLUMN difficulte ENUM('facile','moyen','difficile','expert') DEFAULT 'moyen',
    
   
    ADD INDEX idx_richesse (richesse_naturelle),
    ADD INDEX idx_tech (niveau_technologique),
    ADD INDEX idx_stabilite (stabilite_politique),
    ADD INDEX idx_disponible (disponible_jeu),
    ADD INDEX idx_difficulte (difficulte);


UPDATE country SET
    richesse_naturelle = LEAST(100, GREATEST(10, FLOOR(GNP / 10000))),
    niveau_technologique = CASE
        WHEN GNP > 500000 THEN FLOOR(70 + RAND() * 30)  
        WHEN GNP > 100000 THEN FLOOR(50 + RAND() * 20) 
        ELSE FLOOR(20 + RAND() * 30)                     
    END,
    stabilite_politique = CASE
        WHEN GovernmentForm LIKE '%Republic%' THEN FLOOR(70 + RAND() * 30)
        WHEN GovernmentForm LIKE '%Monarchy%' THEN FLOOR(60 + RAND() * 30)
        ELSE FLOOR(40 + RAND() * 40)
    END,
    puissance_militaire_base = LEAST(1000, GREATEST(10, FLOOR(Population / 100000))),
    capacite_production = LEAST(100, GREATEST(10, FLOOR(GNP / 5000))),
    difficulte = CASE
        WHEN GNP > 500000 THEN 'facile'
        WHEN GNP > 100000 THEN 'moyen'
        WHEN GNP > 10000 THEN 'difficile'
        ELSE 'expert'
    END;


-- TABLES DU JEU 



-- TABLE : JOUEUR

CREATE TABLE joueur (
    id_joueur INT AUTO_INCREMENT PRIMARY KEY,
    pseudo VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    date_inscription DATETIME DEFAULT CURRENT_TIMESTAMP,
    score_total INT DEFAULT 0,
    pays_favori CHAR(3) COMMENT 'FK vers country - Pays préféré du joueur',
    
    INDEX idx_pseudo (pseudo),
    INDEX idx_email (email),
    INDEX idx_score (score_total),
    INDEX idx_pays_favori (pays_favori),
    
    CONSTRAINT fk_joueur_pays_favori
        FOREIGN KEY (pays_favori)
        REFERENCES country(Code)
        ON DELETE SET NULL
        ON UPDATE CASCADE
) ENGINE=InnoDB;


-- TABLE : PARTIE

CREATE TABLE partie (
    id_partie INT AUTO_INCREMENT PRIMARY KEY,
    nom_partie VARCHAR(100) NOT NULL,
    date_debut DATETIME DEFAULT CURRENT_TIMESTAMP,
    tour_actuel INT DEFAULT 1,
    statut ENUM('en_cours', 'terminée') DEFAULT 'en_cours',
    id_gagnant INT NULL,
    code_pays_gagnant CHAR(3) COMMENT 'FK vers country - Pays qui a gagné',
    
    INDEX idx_statut (statut),
    INDEX idx_date_debut (date_debut),
    INDEX idx_pays_gagnant (code_pays_gagnant),
    
    CONSTRAINT fk_partie_pays_gagnant
        FOREIGN KEY (code_pays_gagnant)
        REFERENCES country(Code)
        ON DELETE SET NULL
        ON UPDATE CASCADE
) ENGINE=InnoDB;


ALTER TABLE partie 
    ADD CONSTRAINT fk_partie_gagnant 
    FOREIGN KEY (id_gagnant) REFERENCES joueur(id_joueur) 
    ON DELETE SET NULL 
    ON UPDATE CASCADE;


-- TABLE : PAYS_PARTIE 
CREATE TABLE pays_partie (
    id_pays_partie INT AUTO_INCREMENT PRIMARY KEY,
    id_partie INT NOT NULL,
    code_pays CHAR(3) NOT NULL COMMENT 'FK vers COUNTRY (table principale)',
    id_joueur INT NULL,
    
    -- État du pays dans cette partie
    tresorerie BIGINT DEFAULT 100000,
    puissance_militaire INT DEFAULT 100,
    moral_population INT DEFAULT 75 COMMENT 'Moral de la population (0-100)',
    niveau_recherche INT DEFAULT 0 COMMENT 'Points de recherche accumulés',
    
    INDEX idx_partie (id_partie),
    INDEX idx_pays (code_pays),
    INDEX idx_joueur (id_joueur),
    INDEX idx_tresorerie (tresorerie),
    INDEX idx_puissance (puissance_militaire),
    UNIQUE KEY unique_partie_pays (id_partie, code_pays),
    
    -- PAYS_PARTIE DÉPEND DE COUNTRY 
    CONSTRAINT fk_paysp_country 
        FOREIGN KEY (code_pays) 
        REFERENCES country(Code) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_paysp_partie 
        FOREIGN KEY (id_partie) 
        REFERENCES partie(id_partie) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_paysp_joueur 
        FOREIGN KEY (id_joueur) 
        REFERENCES joueur(id_joueur) 
        ON DELETE SET NULL 
        ON UPDATE CASCADE
) ENGINE=InnoDB COMMENT='Instance d''un pays dans une partie - référence country';


-- TABLE : RELATION_DIPLOMATIQUE 

CREATE TABLE relation_diplomatique (
    id_relation INT AUTO_INCREMENT PRIMARY KEY,
    id_partie INT NOT NULL,
    code_pays1 CHAR(3) NOT NULL COMMENT 'FK vers country',
    code_pays2 CHAR(3) NOT NULL COMMENT 'FK vers country',
    type_relation ENUM('alliance','neutralité','guerre','embargo') DEFAULT 'neutralité',
    niveau_confiance INT DEFAULT 50 COMMENT 'Niveau de confiance (0-100)',
    date_debut DATETIME DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_partie (id_partie),
    INDEX idx_pays1 (code_pays1),
    INDEX idx_pays2 (code_pays2),
    INDEX idx_type (type_relation),
    UNIQUE KEY unique_relation (id_partie, code_pays1, code_pays2),
    
    
    CONSTRAINT fk_relation_pays1
        FOREIGN KEY (code_pays1)
        REFERENCES country(Code)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_relation_pays2
        FOREIGN KEY (code_pays2)
        REFERENCES country(Code)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_relation_partie
        FOREIGN KEY (id_partie)
        REFERENCES partie(id_partie)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
        
    
    CONSTRAINT chk_relation_different CHECK (code_pays1 != code_pays2)
) ENGINE=InnoDB COMMENT='Relations diplomatiques entre pays (country)';


-- TABLE : ALLIANCE

CREATE TABLE alliance (
    id_alliance INT AUTO_INCREMENT PRIMARY KEY,
    nom_alliance VARCHAR(100) NOT NULL,
    id_partie INT NOT NULL,
    date_creation DATETIME DEFAULT CURRENT_TIMESTAMP,
    id_chef INT NULL COMMENT 'pays_partie leader',
    code_pays_fondateur CHAR(3) COMMENT 'FK vers country - Pays fondateur',
    
    INDEX idx_partie (id_partie),
    INDEX idx_chef (id_chef),
    INDEX idx_fondateur (code_pays_fondateur),
    
    CONSTRAINT fk_alliance_fondateur
        FOREIGN KEY (code_pays_fondateur)
        REFERENCES country(Code)
        ON DELETE SET NULL
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_alliance_partie 
        FOREIGN KEY (id_partie) 
        REFERENCES partie(id_partie) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_alliance_chef 
        FOREIGN KEY (id_chef) 
        REFERENCES pays_partie(id_pays_partie) 
        ON DELETE SET NULL 
        ON UPDATE CASCADE
) ENGINE=InnoDB;


-- TABLE : MEMBRE_ALLIANCE

CREATE TABLE membre_alliance (
    id_membre INT AUTO_INCREMENT PRIMARY KEY,
    id_alliance INT NOT NULL,
    id_pays_partie INT NOT NULL,
    date_adhesion DATETIME DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_alliance (id_alliance),
    INDEX idx_pays (id_pays_partie),
    UNIQUE KEY unique_alliance_pays (id_alliance, id_pays_partie),
    
    CONSTRAINT fk_membre_alliance 
        FOREIGN KEY (id_alliance) 
        REFERENCES alliance(id_alliance) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_membre_paysp 
        FOREIGN KEY (id_pays_partie) 
        REFERENCES pays_partie(id_pays_partie) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
) ENGINE=InnoDB;


-- TABLE : CONFLIT

CREATE TABLE conflit (
    id_conflit INT AUTO_INCREMENT PRIMARY KEY,
    nom_conflit VARCHAR(150) NOT NULL,
    id_partie INT NOT NULL,
    code_pays_initiateur CHAR(3) COMMENT 'FK vers country - Pays qui a lancé le conflit',
    tour_debut INT NOT NULL,
    tour_fin INT NULL,
    id_vainqueur_camp ENUM('attaquant', 'défenseur', 'nul') NULL,
    
    INDEX idx_partie (id_partie),
    INDEX idx_tour_debut (tour_debut),
    INDEX idx_initiateur (code_pays_initiateur),
    
    CONSTRAINT fk_conflit_initiateur
        FOREIGN KEY (code_pays_initiateur)
        REFERENCES country(Code)
        ON DELETE SET NULL
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_conflit_partie 
        FOREIGN KEY (id_partie) 
        REFERENCES partie(id_partie) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
) ENGINE=InnoDB;


-- TABLE : BELLIGÉRANT

CREATE TABLE belligerant (
    id_belligerant INT AUTO_INCREMENT PRIMARY KEY,
    id_conflit INT NOT NULL,
    id_pays_partie INT NOT NULL,
    camp ENUM('attaquant', 'défenseur') NOT NULL,
    pertes_militaires INT DEFAULT 0,
    pertes_civiles INT DEFAULT 0,
    cout_economique BIGINT DEFAULT 0,
    
    INDEX idx_conflit (id_conflit),
    INDEX idx_pays (id_pays_partie),
    INDEX idx_camp (camp),
    UNIQUE KEY unique_conflit_pays (id_conflit, id_pays_partie),
    
    CONSTRAINT fk_bellig_conflit 
        FOREIGN KEY (id_conflit) 
        REFERENCES conflit(id_conflit) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_bellig_paysp 
        FOREIGN KEY (id_pays_partie) 
        REFERENCES pays_partie(id_pays_partie) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
) ENGINE=InnoDB;


-- TABLE : RESSOURCE

CREATE TABLE ressource (
    id_ressource INT AUTO_INCREMENT PRIMARY KEY,
    nom_ressource VARCHAR(50) NOT NULL UNIQUE,
    type_ressource ENUM('énergie', 'matière_première', 'nourriture', 'technologie') NOT NULL,
    code_pays_principal_producteur CHAR(3) COMMENT 'FK vers country - Principal producteur mondial',
    
    INDEX idx_type (type_ressource),
    INDEX idx_producteur (code_pays_principal_producteur),
    
    CONSTRAINT fk_ressource_producteur
        FOREIGN KEY (code_pays_principal_producteur)
        REFERENCES country(Code)
        ON DELETE SET NULL
        ON UPDATE CASCADE
) ENGINE=InnoDB;


-- TABLE : RESSOURCE_PAYS 

CREATE TABLE ressource_pays (
    id_ressource_pays INT AUTO_INCREMENT PRIMARY KEY,
    code_pays CHAR(3) NOT NULL COMMENT 'FK vers COUNTRY (table principale)',
    id_ressource INT NOT NULL,
    abondance INT DEFAULT 50 COMMENT 'Abondance naturelle (0-100)',
    accessibilite INT DEFAULT 50 COMMENT 'Facilité d''extraction (0-100)',
    
    INDEX idx_pays (code_pays),
    INDEX idx_ressource (id_ressource),
    INDEX idx_abondance (abondance),
    UNIQUE KEY unique_pays_ressource (code_pays, id_ressource),
    
    -- RESSOURCE_PAYS 
    CONSTRAINT fk_respays_country
        FOREIGN KEY (code_pays)
        REFERENCES country(Code)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_respays_ressource
        FOREIGN KEY (id_ressource)
        REFERENCES ressource(id_ressource)
        ON DELETE CASCADE
        ON UPDATE CASCADE
) ENGINE=InnoDB COMMENT='Ressources naturelles disponibles par pays (country)';


-- TABLE : STOCK_RESSOURCE 

CREATE TABLE stock_ressource (
    id_stock INT AUTO_INCREMENT PRIMARY KEY,
    id_pays_partie INT NOT NULL,
    id_ressource INT NOT NULL,
    quantite BIGINT DEFAULT 0,
    production_tour INT DEFAULT 0,
    
    INDEX idx_pays (id_pays_partie),
    INDEX idx_ressource (id_ressource),
    UNIQUE KEY unique_pays_ressource (id_pays_partie, id_ressource),
    
    CONSTRAINT fk_stock_paysp 
        FOREIGN KEY (id_pays_partie) 
        REFERENCES pays_partie(id_pays_partie) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE,
        
    CONSTRAINT fk_stock_ressource 
        FOREIGN KEY (id_ressource) 
        REFERENCES ressource(id_ressource) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
) ENGINE=InnoDB;


-- INSERTION DES DONNÉES



-- JOUEURS 

INSERT INTO joueur (pseudo, email, date_inscription, score_total, pays_favori) VALUES
('Alex', 'alex@email.com', '2024-01-15 10:30:00', 1500, 'USA'),
('Emma', 'emma@email.com', '2024-03-22 14:45:00', 1200, 'FRA'),
('Max', 'max@email.com', '2024-06-10 09:15:00', 850, 'DEU'),
('Sophia', 'sophia@email.com', '2024-09-05 16:20:00', 1800, 'CHN'),
('Lucas', 'lucas@email.com', '2025-11-18 11:00:00', 500, 'BRA');


-- PARTIES 

INSERT INTO partie (nom_partie, date_debut, tour_actuel, statut, id_gagnant, code_pays_gagnant) VALUES
('Conquête Mondiale 2024', '2024-02-01 20:00:00', 45, 'en_cours', NULL, NULL),
('Europe en Guerre', '2024-05-15 19:30:00', 78, 'en_cours', NULL, NULL),
('Domination Asiatique', '2024-08-20 18:00:00', 100, 'terminée', 4, 'CHN'),
('Alliance Africaine', '2025-01-10 21:00:00', 12, 'en_cours', NULL, NULL),
('Nouvelle Ère', '2026-02-05 20:30:00', 1, 'en_cours', NULL, NULL);


-- PAYS_PARTIE

INSERT INTO pays_partie (id_partie, code_pays, id_joueur, tresorerie, puissance_militaire, moral_population, niveau_recherche) VALUES
-- Partie 1
(1, 'USA', 1, 500000000, 950, 85, 1200),
(1, 'CHN', 2, 480000000, 920, 78, 1100),
(1, 'RUS', 3, 350000000, 880, 70, 900),
(1, 'FRA', 4, 280000000, 650, 82, 850),
(1, 'GBR', 5, 270000000, 640, 80, 820),
-- Partie 2
(2, 'FRA', 5, 320000000, 700, 85, 950),
(2, 'DEU', 2, 310000000, 690, 88, 980),
(2, 'GBR', NULL, 250000000, 550, 75, 700),
-- Partie 3
(3, 'USA', 1, 650000000, 1000, 90, 1500),
(3, 'CHN', 4, 580000000, 950, 85, 1400),
(3, 'JPN', NULL, 200000000, 400, 80, 1000),
-- Partie 4
(4, 'ZAF', 3, 180000000, 450, 70, 600),
(4, 'NGA', 4, 220000000, 480, 65, 550),
-- Partie 5
(5, 'IND', NULL, 300000000, 720, 75, 800),
(5, 'BRA', NULL, 320000000, 800, 78, 750);


-- RELATIONS DIPLOMATIQUES

INSERT INTO relation_diplomatique (id_partie, code_pays1, code_pays2, type_relation, niveau_confiance, date_debut) VALUES
-- Partie 1 - Alliances
(1, 'USA', 'GBR', 'alliance', 95, '2024-02-05 10:00:00'),
(1, 'USA', 'FRA', 'alliance', 90, '2024-02-10 14:30:00'),
(1, 'CHN', 'RUS', 'alliance', 80, '2024-02-08 11:20:00'),
-- Partie 1 - Tensions
(1, 'USA', 'CHN', 'embargo', 25, '2024-02-20 09:00:00'),
(1, 'RUS', 'GBR', 'neutralité', 40, '2024-02-01 20:00:00'),
-- Partie 2 - Europe
(2, 'FRA', 'DEU', 'alliance', 98, '2024-05-16 08:00:00'),
(2, 'FRA', 'GBR', 'alliance', 85, '2024-05-18 10:30:00'),
-- Partie 3
(3, 'USA', 'JPN', 'alliance', 92, '2024-08-22 15:00:00'),
(3, 'CHN', 'USA', 'guerre', 5, '2024-09-01 12:00:00');


-- ALLIANCES 

INSERT INTO alliance (nom_alliance, id_partie, date_creation, id_chef, code_pays_fondateur) VALUES
('OTAN 2024', 1, '2024-02-10 10:00:00', 1, 'USA'),
('Coalition Asiatique', 1, '2024-02-15 14:30:00', 2, 'CHN'),
('Union Européenne', 2, '2024-05-20 09:00:00', 6, 'FRA'),
('Pacte du Sud', 4, '2025-01-25 16:45:00', 12, 'ZAF'),
('Alliance Pacifique', 3, '2024-09-01 11:20:00', 9, 'USA');


-- MEMBRE_ALLIANCE

INSERT INTO membre_alliance (id_alliance, id_pays_partie, date_adhesion) VALUES
-- OTAN
(1, 1, '2024-02-10 10:00:00'),  -- USA
(1, 4, '2024-02-12 15:30:00'),  -- FRA
(1, 5, '2024-02-18 11:45:00'),  -- GBR
-- Coalition Asiatique
(2, 2, '2024-02-15 14:30:00'),  -- CHN
(2, 3, '2024-02-20 09:00:00'),  -- RUS
-- UE
(3, 6, '2024-05-20 09:00:00'),  -- FRA
(3, 7, '2024-05-25 16:20:00'),  -- DEU
-- Pacte du Sud
(4, 12, '2025-01-25 16:45:00'), -- ZAF
(4, 13, '2025-02-01 10:30:00'), -- NGA
-- Alliance Pacifique
(5, 9, '2024-09-01 11:20:00'),  -- USA
(5, 10, '2024-09-05 14:00:00'), -- CHN
(5, 11, '2024-09-10 17:30:00'); -- JPN


-- CONFLITS (avec pays initiateurs)

INSERT INTO conflit (nom_conflit, id_partie, code_pays_initiateur, tour_debut, tour_fin, id_vainqueur_camp) VALUES
('Guerre du Pacifique', 1, 'USA', 15, 35, 'attaquant'),
('Crise Européenne', 2, 'DEU', 40, NULL, NULL),
('Grande Guerre Asiatique', 3, 'CHN', 20, 85, 'défenseur'),
('Conflit Africain', 4, 'NGA', 5, NULL, NULL),
('Guerre Froide', 1, 'RUS', 50, NULL, NULL);


-- BELLIGÉRANTS

INSERT INTO belligerant (id_conflit, id_pays_partie, camp, pertes_militaires, pertes_civiles, cout_economique) VALUES
-- Guerre du Pacifique
(1, 1, 'attaquant', 50, 5000, 50000000),
(1, 2, 'défenseur', 80, 12000, 80000000),
-- Crise Européenne
(2, 6, 'défenseur', 20, 1000, 15000000),
(2, 7, 'défenseur', 15, 800, 12000000),
-- Grande Guerre Asiatique
(3, 9, 'attaquant', 120, 25000, 150000000),
(3, 10, 'défenseur', 90, 18000, 120000000),
-- Conflit Africain
(4, 12, 'attaquant', 10, 500, 5000000),
(4, 13, 'défenseur', 12, 600, 6000000),
-- Guerre Froide
(5, 1, 'attaquant', 0, 0, 10000000),
(5, 3, 'défenseur', 0, 0, 8000000);


-- RESSOURCES (avec principaux producteurs)

INSERT INTO ressource (nom_ressource, type_ressource, code_pays_principal_producteur) VALUES
('Pétrole', 'énergie', 'SAU'),      -- Arabie Saoudite
('Charbon', 'énergie', 'CHN'),      -- Chine
('Uranium', 'énergie', 'KAZ'),      -- Kazakhstan
('Fer', 'matière_première', 'AUS'), -- Australie
('Or', 'matière_première', 'CHN'),  -- Chine
('Blé', 'nourriture', 'CHN'),       -- Chine
('Riz', 'nourriture', 'CHN'),       -- Chine
('Électronique', 'technologie', 'CHN'); -- Chine


-- RESSOURCE_PAYS (Ressources naturelles)

INSERT INTO ressource_pays (code_pays, id_ressource, abondance, accessibilite) VALUES
-- USA - Ressources variées
('USA', 1, 85, 90),  -- Pétrole
('USA', 2, 70, 85),  -- Charbon
('USA', 4, 60, 80),  -- Fer
('USA', 6, 95, 95),  -- Blé
-- Chine - Riche en tout
('CHN', 2, 95, 80),  -- Charbon
('CHN', 4, 90, 75),  -- Fer
('CHN', 5, 70, 70),  -- Or
('CHN', 7, 100, 90), -- Riz
-- Russie - Énergie
('RUS', 1, 95, 70),  -- Pétrole
('RUS', 2, 85, 75),  -- Charbon
('RUS', 3, 90, 65),  -- Uranium
-- France - Limité
('FRA', 3, 40, 80),  -- Uranium
('FRA', 6, 70, 90),  -- Blé
-- Arabie Saoudite - Pétrole
('SAU', 1, 100, 95), -- Pétrole
-- Australie - Minerais
('AUS', 4, 100, 90), -- Fer
('AUS', 5, 85, 85),  -- Or
('AUS', 3, 75, 80);  -- Uranium


-- STOCK_RESSOURCE

INSERT INTO stock_ressource (id_pays_partie, id_ressource, quantite, production_tour) VALUES
-- USA
(1, 1, 5000000, 10000),
(1, 4, 8000000, 15000),
(1, 6, 12000000, 20000),
(1, 8, 3000000, 5000),
-- Chine
(2, 2, 15000000, 30000),
(2, 4, 20000000, 35000),
(2, 7, 25000000, 40000),
(2, 8, 5000000, 8000),
-- Russie
(3, 1, 18000000, 25000),
(3, 3, 2000000, 3000),
(3, 2, 10000000, 20000),
-- France (partie 1)
(4, 3, 1500000, 2000),
(4, 6, 8000000, 12000),
(4, 8, 2000000, 3500),
-- UK
(5, 1, 3000000, 5000),
(5, 5, 1000000, 1500),
-- France (partie 2)
(6, 6, 7000000, 11000),
-- Allemagne
(7, 2, 8000000, 15000),
(7, 8, 4000000, 6000),
-- Inde
(14, 7, 30000000, 50000);

