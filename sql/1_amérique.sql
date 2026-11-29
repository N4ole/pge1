
-- MODIFICATIONS AMÉRIQUE


USE world;


SET FOREIGN_KEY_CHECKS = 0;

-- 1. CANADA ANNEXE DES ÉTATS AMÉRICAINS

SET @pop_transferee = (
    SELECT SUM(Population) 
    FROM city 
    WHERE CountryCode = 'USA' 
    AND District IN ('Michigan', 'Wisconsin', 'Illinois', 'Alaska', 'Washington')
);

SET @surface_transferee = (
    SELECT SurfaceArea FROM country WHERE Code = 'USA'
) * 0.10;


SET @gnp_transfere = (
    SELECT GNP FROM country WHERE Code = 'USA'
) * (@pop_transferee / (SELECT Population FROM country WHERE Code = 'USA'));


UPDATE city 
SET CountryCode = 'CAN' 
WHERE CountryCode = 'USA' 
AND District IN ('Michigan', 'Wisconsin', 'Illinois', 'Alaska', 'Washington');


SET @can_pop = (SELECT Population FROM country WHERE Code = 'CAN');
SET @can_life = (SELECT LifeExpectancy FROM country WHERE Code = 'CAN');
SET @usa_life = (SELECT LifeExpectancy FROM country WHERE Code = 'USA');


UPDATE country 
SET 
    Population = Population + @pop_transferee,
    SurfaceArea = SurfaceArea + @surface_transferee,
    GNP = GNP + @gnp_transfere,
    GNPOld = GNPOld + (@gnp_transfere * 0.95),
    LifeExpectancy = ROUND(
        (@can_life * @can_pop + @usa_life * @pop_transferee) / 
        (@can_pop + @pop_transferee), 
        1
    )
WHERE Code = 'CAN';


UPDATE country 
SET 
    Population = Population - @pop_transferee,
    SurfaceArea = SurfaceArea - @surface_transferee,
    GNP = GNP - @gnp_transfere,
    GNPOld = GNPOld - (@gnp_transfere * 0.95)
WHERE Code = 'USA';


-- 2. QUÉBEC-ONTARIO : NOUVEL ÉTAT 



SET @pop_qon = (
    SELECT SUM(Population) 
    FROM city 
    WHERE CountryCode = 'CAN' 
    AND (District = 'Québec' OR District = 'Ontario')
);


INSERT INTO country (
    Code, Name, Continent, Region, SurfaceArea, 
    IndepYear, Population, LifeExpectancy, GNP, GNPOld,
    LocalName, GovernmentForm, HeadOfState, Capital, Code2
)
VALUES (
    'QON',
    'Quebec-Ontario Federation',
    'North America',
    'North America',
    1542056,  
    2024,
    @pop_qon,
    79.5,
    (@pop_qon * 35000 / 1000000),  
    (@pop_qon * 33000 / 1000000),  
    'Fédération Québec-Ontario',
    'Federal Republic',
    'Prime Minister',
    NULL,  
    'QO'
);


UPDATE city 
SET CountryCode = 'QON' 
WHERE CountryCode = 'CAN' 
AND (District = 'Québec' OR District = 'Ontario');


UPDATE country 
SET Capital = (SELECT ID FROM city WHERE Name = 'Montréal' AND CountryCode = 'QON' LIMIT 1)
WHERE Code = 'QON';


INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
VALUES 
    ('QON', 'French', 'T', 65.0),
    ('QON', 'English', 'T', 35.0);


UPDATE country 
SET 
    Population = Population - @pop_qon,
    SurfaceArea = SurfaceArea - 1542056,
    GNP = GNP - (SELECT GNP FROM country WHERE Code = 'QON'),
    GNPOld = GNPOld - (SELECT GNPOld FROM country WHERE Code = 'QON')
WHERE Code = 'CAN';


-- 3. USA ANNEXE MEXIQUE, CUBA, VENEZUELA, COLOMBIE



SET @mex_pop = (SELECT Population FROM country WHERE Code = 'MEX');
SET @mex_surface = (SELECT SurfaceArea FROM country WHERE Code = 'MEX');
SET @mex_gnp = (SELECT GNP FROM country WHERE Code = 'MEX');
SET @mex_gnpold = (SELECT GNPOld FROM country WHERE Code = 'MEX');


UPDATE city SET CountryCode = 'USA' WHERE CountryCode = 'MEX';


SET @cub_pop = (SELECT Population FROM country WHERE Code = 'CUB');
SET @cub_surface = (SELECT SurfaceArea FROM country WHERE Code = 'CUB');
SET @cub_gnp = IFNULL((SELECT GNP FROM country WHERE Code = 'CUB'), 0);
SET @cub_gnpold = IFNULL((SELECT GNPOld FROM country WHERE Code = 'CUB'), 0);


UPDATE city SET CountryCode = 'USA' WHERE CountryCode = 'CUB';


SET @ven_pop = (SELECT Population FROM country WHERE Code = 'VEN');
SET @ven_surface = (SELECT SurfaceArea FROM country WHERE Code = 'VEN');
SET @ven_gnp = IFNULL((SELECT GNP FROM country WHERE Code = 'VEN'), 0);
SET @ven_gnpold = IFNULL((SELECT GNPOld FROM country WHERE Code = 'VEN'), 0);


UPDATE city SET CountryCode = 'USA' WHERE CountryCode = 'VEN';


SET @col_pop = (SELECT Population FROM country WHERE Code = 'COL');
SET @col_surface = (SELECT SurfaceArea FROM country WHERE Code = 'COL');
SET @col_gnp = IFNULL((SELECT GNP FROM country WHERE Code = 'COL'), 0);
SET @col_gnpold = IFNULL((SELECT GNPOld FROM country WHERE Code = 'COL'), 0);


UPDATE city SET CountryCode = 'USA' WHERE CountryCode = 'COL';


UPDATE country 
SET 
    Population = Population + @mex_pop + @cub_pop + @ven_pop + @col_pop,
    SurfaceArea = SurfaceArea + @mex_surface + @cub_surface + @ven_surface + @col_surface,
    GNP = GNP + @mex_gnp + @cub_gnp + @ven_gnp + @col_gnp,
    GNPOld = GNPOld + @mex_gnpold + @cub_gnpold + @ven_gnpold + @col_gnpold
WHERE Code = 'USA';


INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
VALUES ('USA', 'Spanish', 'F', 25.0)
ON DUPLICATE KEY UPDATE Percentage = Percentage + 25.0;


DELETE FROM countrylanguage WHERE CountryCode IN ('MEX', 'CUB', 'VEN', 'COL');
DELETE FROM country WHERE Code IN ('MEX', 'CUB', 'VEN', 'COL');


-- 4. NOUVEAUX ÉTATS-UNIS D'AMÉRIQUE


SET @nua_pop = (
    SELECT SUM(Population) 
    FROM country 
    WHERE Code IN ('ECU', 'PER', 'BOL', 'CHL', 'ARG', 'PRY', 'URY')
);

SET @nua_surface = (
    SELECT SUM(SurfaceArea) 
    FROM country 
    WHERE Code IN ('ECU', 'PER', 'BOL', 'CHL', 'ARG', 'PRY', 'URY')
);

SET @nua_gnp = (
    SELECT SUM(IFNULL(GNP, 0)) 
    FROM country 
    WHERE Code IN ('ECU', 'PER', 'BOL', 'CHL', 'ARG', 'PRY', 'URY')
);

SET @nua_gnpold = (
    SELECT SUM(IFNULL(GNPOld, 0)) 
    FROM country 
    WHERE Code IN ('ECU', 'PER', 'BOL', 'CHL', 'ARG', 'PRY', 'URY')
);

SET @nua_life = (
    SELECT AVG(LifeExpectancy) 
    FROM country 
    WHERE Code IN ('ECU', 'PER', 'BOL', 'CHL', 'ARG', 'PRY', 'URY')
);


INSERT INTO country (
    Code, Name, Continent, Region, SurfaceArea, 
    IndepYear, Population, LifeExpectancy, GNP, GNPOld,
    LocalName, GovernmentForm, HeadOfState, Capital, Code2
)
VALUES (
    'NUA',
    'New United States of America',
    'South America',
    'South America',
    @nua_surface,
    2024,
    @nua_pop,
    ROUND(@nua_life, 1),
    @nua_gnp,
    @nua_gnpold,
    'Nuevos Estados Unidos de América',
    'Federal Republic',
    'President',
    (SELECT ID FROM city WHERE Name = 'Buenos Aires' LIMIT 1),
    'NU'
);


UPDATE city 
SET CountryCode = 'NUA' 
WHERE CountryCode IN ('ECU', 'PER', 'BOL', 'CHL', 'ARG', 'PRY', 'URY');


INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
VALUES ('NUA', 'Spanish', 'T', 92.0);


INSERT INTO countrylanguage (CountryCode, Language, IsOfficial, Percentage)
SELECT 'NUA', Language, 'F', AVG(Percentage)
FROM countrylanguage
WHERE CountryCode IN ('ECU', 'PER', 'BOL', 'CHL', 'ARG', 'PRY', 'URY')
AND Language != 'Spanish'
GROUP BY Language
HAVING AVG(Percentage) > 5;



-- Supprimer les anciens pays
DELETE FROM countrylanguage 
WHERE CountryCode IN ('ECU', 'PER', 'BOL', 'CHL', 'ARG', 'PRY', 'URY');

DELETE FROM country 
WHERE Code IN ('ECU', 'PER', 'BOL', 'CHL', 'ARG', 'PRY', 'URY');


SET FOREIGN_KEY_CHECKS = 1;

