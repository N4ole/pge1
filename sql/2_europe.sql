
-- MODIFICATIONS EUROPE

USE world;

SET FOREIGN_KEY_CHECKS = 0;


-- 1. BRETAGNE COLONISE LA NORMANDIE

SET @brt_pop = (
    SELECT SUM(Population) 
    FROM city 
    WHERE CountryCode = 'FRA' 
    AND Name IN ('Rennes', 'Brest', 'Nantes', 'Saint-Nazaire', 'Lorient', 'Vannes',
                 'Caen', 'Le Havre', 'Rouen', 'Cherbourg-Octeville')
);


INSERT INTO country (
    Code, Name, Continent, Region, SurfaceArea, 
    IndepYear, Population, LifeExpectancy, GNP, GNPOld,
    LocalName, GovernmentForm, HeadOfState, Capital, Code2
)
VALUES (
    'BRT',
    'Brittany',
    'Europe',
    'Western Europe',
    45000,  
    2024,
    @brt_pop,
    79.5,
    (@brt_pop * 32000 / 1000000),  
    (@brt_pop * 30000 / 1000000),
    'Breizh',
    'Republic',
    'President of Brittany',
    NULL,
    'BR'
);


UPDATE city 
SET CountryCode = 'BRT' 
WHERE CountryCode = 'FRA' 
AND Name IN ('Rennes', 'Brest', 'Nantes', 'Saint-Nazaire', 'Lorient', 'Vannes',
             'Caen', 'Le Havre', 'Rouen', 'Cherbourg-Octeville');


UPDATE country 
SET Capital = (SELECT ID FROM city WHERE Name = 'Rennes' AND CountryCode = 'BRT' LIMIT 1)
WHERE Code = 'BRT';


INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
VALUES 
    ('BRT', 'Breton', 'T', 55.0),
    ('BRT', 'French', 'T', 45.0);


UPDATE country 
SET 
    Population = Population - @brt_pop,
    SurfaceArea = SurfaceArea - 45000,
    GNP = GNP - (SELECT GNP FROM country WHERE Code = 'BRT'),
    GNPOld = GNPOld - (SELECT GNPOld FROM country WHERE Code = 'BRT')
WHERE Code = 'FRA';


-- 2. RÉPUBLIQUE DU VAL DE LOIRE



SET @vdl_pop = (
    SELECT SUM(Population) 
    FROM city 
    WHERE CountryCode = 'FRA' 
    AND Name IN ('Tours', 'Orléans', 'Bourges', 'Blois', 'Châteauroux')
);


INSERT INTO country (
    Code, Name, Continent, Region, SurfaceArea, 
    IndepYear, Population, LifeExpectancy, GNP, GNPOld,
    LocalName, GovernmentForm, HeadOfState, Capital, Code2
)
VALUES (
    'VDL',
    'Republic of Val de Loire',
    'Europe',
    'Western Europe',
    39151,  
    2024,
    @vdl_pop,
    80.0,
    (@vdl_pop * 28000 / 1000000),
    (@vdl_pop * 26500 / 1000000),
    'République du Val de Loire',
    'Republic',
    'President of Val de Loire',
    NULL,
    'VL'
);


UPDATE city 
SET CountryCode = 'VDL' 
WHERE CountryCode = 'FRA' 
AND Name IN ('Tours', 'Orléans', 'Bourges', 'Blois', 'Châteauroux');


UPDATE country 
SET Capital = (SELECT ID FROM city WHERE Name = 'Tours' AND CountryCode = 'VDL' LIMIT 1)
WHERE Code = 'VDL';


INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
VALUES ('VDL', 'French', 'T', 100.0);


UPDATE country 
SET 
    Population = Population - @vdl_pop,
    SurfaceArea = SurfaceArea - 39151,
    GNP = GNP - (SELECT GNP FROM country WHERE Code = 'VDL'),
    GNPOld = GNPOld - (SELECT GNPOld FROM country WHERE Code = 'VDL')
WHERE Code = 'FRA';


-- 3. CITÉ-ÉTAT DE LYON


SET @lyon_pop = (SELECT Population FROM city WHERE Name = 'Lyon' AND CountryCode = 'FRA' LIMIT 1);
SET @lyon_id = (SELECT ID FROM city WHERE Name = 'Lyon' AND CountryCode = 'FRA' LIMIT 1);

INSERT INTO country (
    Code, Name, Continent, Region, SurfaceArea, 
    IndepYear, Population, LifeExpectancy, GNP, GNPOld,
    LocalName, GovernmentForm, HeadOfState, Capital, Code2
)
VALUES (
    'LYO',
    'City-State of Lyon',
    'Europe',
    'Western Europe',
    500,
    2024,
    @lyon_pop,
    81.0,
    (@lyon_pop * 45000 / 1000000),
    (@lyon_pop * 43000 / 1000000),
    'État de Lyon',
    'City-State',
    'Mayor of Lyon',
    @lyon_id,
    'LY'
);

UPDATE city SET CountryCode = 'LYO' WHERE Name = 'Lyon' AND CountryCode = 'FRA';

INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
VALUES ('LYO', 'French', 'T', 100.0);


-- 4. CITÉ-ÉTAT DE CAEN



UPDATE city SET CountryCode = 'FRA' WHERE Name = 'Caen' AND CountryCode = 'BRT';


SET @caen_pop = (SELECT Population FROM city WHERE Name = 'Caen' LIMIT 1);

UPDATE country 
SET Population = Population - @caen_pop 
WHERE Code = 'BRT';


SET @caen_id = (SELECT ID FROM city WHERE Name = 'Caen' LIMIT 1);

INSERT INTO country (
    Code, Name, Continent, Region, SurfaceArea, 
    IndepYear, Population, LifeExpectancy, GNP, GNPOld,
    LocalName, GovernmentForm, HeadOfState, Capital, Code2
)
VALUES (
    'CAE',
    'City-State of Caen',
    'Europe',
    'Western Europe',
    300,
    2024,
    @caen_pop,
    80.0,
    (@caen_pop * 35000 / 1000000),
    (@caen_pop * 33000 / 1000000),
    'État de Caen',
    'City-State',
    'Mayor of Caen',
    @caen_id,
    'CA'
);

UPDATE city SET CountryCode = 'CAE' WHERE Name = 'Caen';

INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
VALUES ('CAE', 'French', 'T', 100.0);


-- 5. CITÉ-ÉTAT DE LILLE


SET @lille_pop = (SELECT Population FROM city WHERE Name = 'Lille' AND CountryCode = 'FRA' LIMIT 1);
SET @lille_id = (SELECT ID FROM city WHERE Name = 'Lille' AND CountryCode = 'FRA' LIMIT 1);

INSERT INTO country (
    Code, Name, Continent, Region, SurfaceArea, 
    IndepYear, Population, LifeExpectancy, GNP, GNPOld,
    LocalName, GovernmentForm, HeadOfState, Capital, Code2
)
VALUES (
    'LIL',
    'City-State of Lille',
    'Europe',
    'Western Europe',
    400,
    2024,
    @lille_pop,
    79.0,
    (@lille_pop * 38000 / 1000000),
    (@lille_pop * 36000 / 1000000),
    'État de Lille',
    'City-State',
    'Mayor of Lille',
    @lille_id,
    'LI'
);

UPDATE city SET CountryCode = 'LIL' WHERE Name = 'Lille' AND CountryCode = 'FRA';

INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
VALUES ('LIL', 'French', 'T', 100.0);


UPDATE country 
SET 
    Population = Population - @lyon_pop - @lille_pop,
    SurfaceArea = SurfaceArea - 900,
    GNP = GNP - (
        (SELECT GNP FROM country WHERE Code = 'LYO') +
        (SELECT GNP FROM country WHERE Code = 'LIL')
    )
WHERE Code = 'FRA';


-- 6. LIECHTENSTEIN ANNEXE SUISSE ET LOMBARDIE



SET @che_pop = (SELECT Population FROM country WHERE Code = 'CHE');
SET @che_surface = (SELECT SurfaceArea FROM country WHERE Code = 'CHE');
SET @che_gnp = (SELECT GNP FROM country WHERE Code = 'CHE');
SET @che_gnpold = (SELECT GNPOld FROM country WHERE Code = 'CHE');


UPDATE city SET CountryCode = 'LIE' WHERE CountryCode = 'CHE';


SET @lombardia_pop = (
    SELECT SUM(Population) 
    FROM city 
    WHERE CountryCode = 'ITA' 
    AND District = 'Lombardia'
);


UPDATE city 
SET CountryCode = 'LIE' 
WHERE CountryCode = 'ITA' 
AND District = 'Lombardia';


UPDATE country 
SET 
    Name = 'Greater Liechtenstein',
    LocalName = 'Grossliechtenstein',
    Population = Population + @che_pop + @lombardia_pop,
    SurfaceArea = SurfaceArea + @che_surface + 23844,  
    GNP = GNP + @che_gnp + (@lombardia_pop * 35000 / 1000000),
    GNPOld = GNPOld + @che_gnpold + (@lombardia_pop * 33000 / 1000000),
    Capital = (SELECT ID FROM city WHERE Name = 'Zürich' AND CountryCode = 'LIE' LIMIT 1)
WHERE Code = 'LIE';


INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
SELECT 'LIE', Language, IsOfficial, Percentage * 0.8
FROM countrylanguage
WHERE CountryCode = 'CHE';

INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
VALUES ('LIE', 'Italian', 'T', 15.0)
ON DUPLICATE KEY UPDATE Percentage = Percentage + 15.0;


UPDATE country 
SET 
    Population = Population - @lombardia_pop,
    SurfaceArea = SurfaceArea - 23844,
    GNP = GNP - (@lombardia_pop * 35000 / 1000000),
    GNPOld = GNPOld - (@lombardia_pop * 33000 / 1000000)
WHERE Code = 'ITA';

-- Supprimer la Suisse
DELETE FROM countrylanguage WHERE CountryCode = 'CHE';
DELETE FROM country WHERE Code = 'CHE';

SET FOREIGN_KEY_CHECKS = 1;

