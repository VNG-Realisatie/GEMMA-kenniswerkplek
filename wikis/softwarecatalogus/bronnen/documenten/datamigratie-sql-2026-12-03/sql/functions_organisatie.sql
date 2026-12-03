-- Functies voor datamigratie organisaties 
--
-- Uniformeer Nederlandse telefoonnummers — mobiel en vast — naar een goed leesbaar internationaal formaat
--
DELIMITER //
DROP FUNCTION IF EXISTS normaliseer_telefoon //
CREATE FUNCTION normaliseer_telefoon(
    raw_telefoon TEXT,
    type_filter ENUM('mobiel', 'vast', 'alle')
)
RETURNS TEXT
DETERMINISTIC
BEGIN
    DECLARE nummerschoon TEXT;
    DECLARE netnummer TEXT;
    DECLARE abonneenr TEXT;
    DECLARE resultaat TEXT;
    DECLARE scheiding INT;
    DECLARE pos_streep INT;
    DECLARE pos_spatie INT;
    
    -- Afvangen van lege of null invoer - EERST controleren voordat REGEXP wordt gebruikt
    IF raw_telefoon IS NULL OR LENGTH(TRIM(raw_telefoon)) = 0 THEN
        RETURN NULL;
    END IF;
    
    -- Extra veiligheidscheck: zorg dat raw_telefoon niet NULL is
    SET raw_telefoon = COALESCE(raw_telefoon, '');
    IF raw_telefoon = '' THEN
        RETURN NULL;
    END IF;
    
    -- 1. Alleen cijfers gebruiken voor matching - veilige manier
    SET nummerschoon = raw_telefoon;
    SET nummerschoon = REPLACE(nummerschoon, ' ', '');
    SET nummerschoon = REPLACE(nummerschoon, '-', '');
    SET nummerschoon = REPLACE(nummerschoon, '+', '');
    SET nummerschoon = REPLACE(nummerschoon, '(', '');
    SET nummerschoon = REPLACE(nummerschoon, ')', '');
    SET nummerschoon = REPLACE(nummerschoon, '.', '');
    
    -- Controleer of er nog cijfers over zijn
    IF nummerschoon IS NULL OR LENGTH(nummerschoon) = 0 THEN
        RETURN NULL;
    END IF;
    
    -- 2. Gemeentelijk 14-nummer
    IF nummerschoon LIKE '14%' AND LENGTH(nummerschoon) BETWEEN 5 AND 6 THEN
        IF type_filter IN ('alle', 'vast') THEN
            SET resultaat = CONCAT('14 ', SUBSTRING(nummerschoon, 3));
        ELSE
            SET resultaat = NULL;
        END IF;
        
    -- 3. Mobiele nummers
    ELSEIF (nummerschoon LIKE '06%' AND LENGTH(nummerschoon) = 10) 
        OR (nummerschoon LIKE '00316%' AND LENGTH(nummerschoon) = 13) 
        OR (nummerschoon LIKE '316%' AND LENGTH(nummerschoon) = 11) THEN
        IF type_filter IN ('alle', 'mobiel') THEN
            SET resultaat = CONCAT('+31 6 ', RIGHT(nummerschoon, 8));
        ELSE
            SET resultaat = NULL;
        END IF;
        
    -- 4. Bedrijfsnummer 088
    ELSEIF nummerschoon LIKE '088%' AND LENGTH(nummerschoon) BETWEEN 9 AND 10 THEN
        IF type_filter IN ('alle', 'vast') THEN
            SET resultaat = CONCAT('+31 88 ', SUBSTRING(nummerschoon, 4));
        ELSE
            SET resultaat = NULL;
        END IF;
        
    -- 5. Vaste nummers (alle 0-nummers die niet mobiel zijn)
    ELSEIF nummerschoon LIKE '0%' 
        AND NOT (nummerschoon LIKE '06%' AND LENGTH(nummerschoon) = 10) THEN
        IF type_filter IN ('alle', 'vast') THEN
            -- Zoek posities van scheidingstekens
            SET pos_streep = LOCATE('-', raw_telefoon);
            SET pos_spatie = LOCATE(' ', raw_telefoon);
            
            -- Zet scheiding op basis van eerste scheidingsteken dat voorkomt
            IF pos_streep > 0 AND (pos_spatie = 0 OR pos_streep < pos_spatie) THEN
                SET scheiding = pos_streep;
            ELSEIF pos_spatie > 0 THEN
                SET scheiding = pos_spatie;
            ELSE
                SET scheiding = NULL;
            END IF;
            
            -- Alleen substring doen als scheiding bekend is EN het een geldig formaat is
            IF scheiding IS NOT NULL AND LENGTH(nummerschoon) BETWEEN 9 AND 11 THEN
                -- Veilige extractie van netnummer en abonneenummer
                SET netnummer = SUBSTRING(raw_telefoon, 1, scheiding - 1);
                SET abonneenr = SUBSTRING(raw_telefoon, scheiding + 1);
                
                -- Schoon maken zonder REGEXP
                SET netnummer = REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(
                    netnummer, ' ', ''), '-', ''), '+', ''), '(', ''), ')', ''), '.', ''), '/', ''), '\\', '');
                SET abonneenr = REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(
                    abonneenr, ' ', ''), '-', ''), '+', ''), '(', ''), ')', ''), '.', ''), '/', ''), '\\', '');
                
                -- Verwijder leading 0 van netnummer
                IF LEFT(netnummer, 1) = '0' THEN
                    SET netnummer = SUBSTRING(netnummer, 2);
                END IF;
                
                SET resultaat = CONCAT('+31 ', netnummer, ' ', abonneenr);
            ELSEIF LENGTH(nummerschoon) BETWEEN 9 AND 11 AND SUBSTRING(nummerschoon, 2, 1) BETWEEN '1' AND '9' THEN
                -- Fallback: gebruik standaard 3 of 4 cijfers voor netnummer (alleen voor geldige lengtes)
                SET netnummer = SUBSTRING(nummerschoon, 2, 2);
                IF netnummer IN ('10', '13', '20', '30', '40', '50') THEN
                    SET netnummer = SUBSTRING(nummerschoon, 2, 2);
                    SET abonneenr = SUBSTRING(nummerschoon, 4);
                ELSEIF SUBSTRING(nummerschoon, 2, 3) IN (
                    '026','035','036','038','043','045','046','053','055','058',
                    '070','071','072','073','074','075','076','077','078','079'
                ) THEN
                    SET netnummer = SUBSTRING(nummerschoon, 2, 3);
                    SET abonneenr = SUBSTRING(nummerschoon, 5);
                ELSE
                    SET netnummer = SUBSTRING(nummerschoon, 2, 4);
                    SET abonneenr = SUBSTRING(nummerschoon, 6);
                END IF;
                SET resultaat = CONCAT('+31 ', netnummer, ' ', abonneenr);
            ELSE
                -- Ongeldig formaat: geef originele waarde terug ongewijzigd
                SET resultaat = raw_telefoon;
            END IF;
        ELSE
            SET resultaat = NULL;
        END IF;
        
    -- 6. Niet herkend
    ELSE
        SET resultaat = NULL;
    END IF;
    
    RETURN resultaat;
END//

--
-- Functie voor het opsplitsen van namen
--
DROP FUNCTION IF EXISTS splits_naam //
CREATE FUNCTION splits_naam(
    naam TEXT,
    deel ENUM('voornaam', 'tussenvoegsel', 'achternaam')
)
RETURNS TEXT
DETERMINISTIC
BEGIN
    DECLARE heeft_spatie BOOLEAN DEFAULT FALSE;
    DECLARE heeft_email BOOLEAN DEFAULT FALSE;
    DECLARE email_deel TEXT;
    DECLARE voornaam_deel TEXT;
    DECLARE tussenvoegsel_deel TEXT;
    DECLARE achternaam_deel TEXT;
    
    -- Null/lege controle
    IF naam IS NULL OR LENGTH(TRIM(naam)) = 0 THEN
        RETURN NULL;
    END IF;
    
    SET naam = TRIM(naam);
    SET heeft_email = LOCATE('@', naam) > 0;
    SET heeft_spatie = LOCATE(' ', naam) > 0;
    
    -- Email format verwerken
    IF heeft_email THEN
        SET email_deel = SUBSTRING_INDEX(naam, '@', 1);
        
        -- Voornaam uit email
        IF LOCATE('.', email_deel) = 0 THEN
            -- Geen punt: hele email deel is voornaam
            SET voornaam_deel = email_deel;
            SET achternaam_deel = NULL;
        ELSE
            -- Met punt: splits op punten
            SET voornaam_deel = SUBSTRING_INDEX(email_deel, '.', 1);
            SET achternaam_deel = SUBSTRING_INDEX(email_deel, '.', -1);
            
            -- Tussenvoegsel uit email (tussen voornaam en achternaam)
            IF LOCATE('.', email_deel) > 0 AND LOCATE('.', email_deel) != LENGTH(email_deel) - LENGTH(SUBSTRING_INDEX(email_deel, '.', -1)) THEN
                SET tussenvoegsel_deel = SUBSTRING_INDEX(SUBSTRING_INDEX(email_deel, '.', -2), '.', 1);
                IF LOWER(tussenvoegsel_deel) NOT IN ('van', 'der', 'de', 'den', 'van der', 'van den', 'van de', 'ter', 'ten', 'te') THEN
                    SET tussenvoegsel_deel = NULL;
                END IF;
            END IF;
        END IF;
        
    -- Gewone naam format
    ELSE
        IF NOT heeft_spatie THEN
            -- Geen spaties: hele naam is voornaam
            SET voornaam_deel = naam;
            SET achternaam_deel = NULL;
        ELSE
            -- Met spaties: splits op spatie
            SET voornaam_deel = SUBSTRING_INDEX(naam, ' ', 1);
            SET achternaam_deel = SUBSTRING_INDEX(naam, ' ', -1);
            
            -- Tussenvoegsel zoeken
            CASE
                WHEN LOWER(naam) LIKE '%van der%' THEN SET tussenvoegsel_deel = 'van der';
                WHEN LOWER(naam) LIKE '%van den%' THEN SET tussenvoegsel_deel = 'van den';
                WHEN LOWER(naam) LIKE '%van de%' THEN SET tussenvoegsel_deel = 'van de';
                WHEN LOWER(naam) LIKE '%van%' THEN SET tussenvoegsel_deel = 'van';
                WHEN LOWER(naam) LIKE '%der%' THEN SET tussenvoegsel_deel = 'der';
                WHEN LOWER(naam) LIKE '%den%' THEN SET tussenvoegsel_deel = 'den';
                WHEN LOWER(naam) LIKE '%de%' THEN SET tussenvoegsel_deel = 'de';
                WHEN LOWER(naam) LIKE '%ter%' THEN SET tussenvoegsel_deel = 'ter';
                WHEN LOWER(naam) LIKE '%ten%' THEN SET tussenvoegsel_deel = 'ten';
                WHEN LOWER(naam) LIKE '%te%' THEN SET tussenvoegsel_deel = 'te';
                ELSE SET tussenvoegsel_deel = NULL;
            END CASE;
        END IF;
    END IF;
    
    -- Kapitalisatie toepassen en gewenste deel teruggeven
    CASE deel
        WHEN 'voornaam' THEN
            IF voornaam_deel IS NULL THEN
                RETURN NULL;
            ELSEIF voornaam_deel LIKE '%.%' THEN
                -- Initialen: volledig kapitaliseren
                RETURN UPPER(voornaam_deel);
            ELSE
                -- Gewone naam: eerste letter kapitaliseren
                RETURN CONCAT(UPPER(LEFT(voornaam_deel, 1)), LOWER(SUBSTRING(voornaam_deel, 2)));
            END IF;
            
        WHEN 'tussenvoegsel' THEN
            RETURN tussenvoegsel_deel;
            
        WHEN 'achternaam' THEN
            IF achternaam_deel IS NULL THEN
                RETURN NULL;
            ELSE
                -- Eerste letter kapitaliseren
                RETURN CONCAT(UPPER(LEFT(achternaam_deel, 1)), LOWER(SUBSTRING(achternaam_deel, 2)));
            END IF;
    END CASE;
    
    RETURN NULL;
END//

--
-- genereren van test email-adressen
--
DROP FUNCTION IF EXISTS genereer_test_email //
CREATE FUNCTION genereer_test_email(origineel_email TEXT, voornaam TEXT)
RETURNS TEXT
DETERMINISTIC
BEGIN
    IF origineel_email IS NULL OR LENGTH(TRIM(origineel_email)) = 0 THEN
        RETURN NULL;
    END IF;
    
    RETURN CONCAT('[testadres]+', voornaam, '@example.org');
END//

--
-- conversie van rollen
--
DROP FUNCTION IF EXISTS formatteer_rollen //
CREATE FUNCTION formatteer_rollen(roles TEXT)
RETURNS TEXT
DETERMINISTIC
BEGIN
    DECLARE result TEXT DEFAULT '';
    
    IF roles IS NULL OR LENGTH(TRIM(roles)) = 0 THEN
        RETURN NULL;
    END IF;
    
    -- Gebruik CONCAT_WS om lege waarden te negeren
    SET result = CONCAT_WS(', ',
        CASE WHEN FIND_IN_SET(5, roles) > 0 OR FIND_IN_SET(10, roles) > 0 THEN 'Gebruik-beheerder' END,
        CASE WHEN FIND_IN_SET(6, roles) > 0 THEN 'Gebruik-raadpleger' END,
        CASE WHEN FIND_IN_SET(7, roles) > 0 THEN 'Functioneel-beheerder' END,
        CASE WHEN FIND_IN_SET(8, roles) > 0 THEN 'VNG-raadpleger' END,
        CASE WHEN FIND_IN_SET(9, roles) > 0 THEN 'Aanbod-beheerder' END
    );
    
    RETURN NULLIF(result, '');
END//

DELIMITER ;