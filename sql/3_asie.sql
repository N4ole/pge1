
-- MODIFICATIONS ASIE


USE world;

SET FOREIGN_KEY_CHECKS = 0;


-- LA GRANDE CORÉE



SET @gkr_pop = (
    SELECT SUM(Population) 
    FROM country 
    WHERE Code IN ('PRK', 'KOR', 'CHN', 'JPN')
);

SET @gkr_surface = (
    SELECT SUM(SurfaceArea) 
    FROM country 
    WHERE Code IN ('PRK', 'KOR', 'CHN', 'JPN')
);

SET @gkr_gnp = (
    SELECT SUM(IFNULL(GNP, 0)) 
    FROM country 
    WHERE Code IN ('PRK', 'KOR', 'CHN', 'JPN')
);

SET @gkr_gnpold = (
    SELECT SUM(IFNULL(GNPOld, 0)) 
    FROM country 
    WHERE Code IN ('PRK', 'KOR', 'CHN', 'JPN')
);


SET @gkr_life = (
    SELECT SUM(LifeExpectancy * Population) / SUM(Population)
    FROM country 
    WHERE Code IN ('PRK', 'KOR', 'CHN', 'JPN')
);


INSERT INTO country (
    Code, Name, Continent, Region, SurfaceArea, 
    IndepYear, Population, LifeExpectancy, GNP, GNPOld,
    LocalName, GovernmentForm, HeadOfState, Capital, Code2
)
VALUES (
    'GKR',
    'Greater Korea Empire',
    'Asia',
    'Eastern Asia',
    @gkr_surface,
    2024,
    @gkr_pop,
    ROUND(@gkr_life, 1),
    @gkr_gnp,
    @gkr_gnpold,
    '대한제국',
    'Empire',
    'Supreme Leader Kim',
    (SELECT ID FROM city WHERE Name = 'Seoul' LIMIT 1),
    'GK'
);


UPDATE city 
SET CountryCode = 'GKR' 
WHERE CountryCode IN ('PRK', 'KOR', 'CHN', 'JPN');


INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
VALUES 
    ('GKR', 'Korean', 'T', 15.0),
    ('GKR', 'Chinese', 'T', 70.0),
    ('GKR', 'Japanese', 'T', 10.0),
    ('GKR', 'Cantonese', 'F', 5.0);


INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
SELECT 'GKR', Language, 'F', AVG(Percentage) * 0.5
FROM countrylanguage
WHERE CountryCode IN ('CHN', 'JPN')
AND Language NOT IN ('Korean', 'Chinese', 'Japanese', 'Cantonese')
AND Percentage > 1
GROUP BY Language;

-- Supprimer les anciens pays
DELETE FROM countrylanguage WHERE CountryCode IN ('PRK', 'KOR', 'CHN', 'JPN');
DELETE FROM country WHERE Code IN ('PRK', 'KOR', 'CHN', 'JPN');

SET FOREIGN_KEY_CHECKS = 1;

