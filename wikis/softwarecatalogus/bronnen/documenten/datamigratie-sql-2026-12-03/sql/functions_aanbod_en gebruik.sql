-- Functies voor datamigratie SWC
--
--
-- genereer op basis van een string een stabiele UUID
--
DELIMITER //
DROP FUNCTION IF EXISTS stable_uuid //
CREATE FUNCTION stable_uuid(input_string TEXT) RETURNS CHAR(36)
DETERMINISTIC
BEGIN
  DECLARE sha CHAR(40);
  DECLARE s1 CHAR(8);
  DECLARE s2 CHAR(4);
  DECLARE s3 CHAR(4);
  DECLARE s4 CHAR(4);
  DECLARE s5 CHAR(12);

  SET sha = LOWER(SHA1(input_string));

  SET s1 = SUBSTRING(sha, 1, 8);
  SET s2 = SUBSTRING(sha, 9, 4);
  SET s3 = CONCAT('5', SUBSTRING(sha, 14, 3)); -- version 5
  SET s4 = CONCAT(
    HEX(CONV(SUBSTRING(sha, 17, 2), 16, 10) & 0x3F | 0x80),
    SUBSTRING(sha, 19, 2)
  );
  SET s4 = LOWER(LEFT(s4, 4)); -- trim to 4 chars in case of overflow
  SET s5 = SUBSTRING(sha, 21, 12);

  RETURN CONCAT(s1, '-', s2, '-', s3, '-', s4, '-', s5);
END //

-- Trims, filtert betekenisloze waarden en vervangt door standaardresultaat
DROP FUNCTION IF EXISTS normaliseer_naam //
CREATE FUNCTION normaliseer_naam(naamString TEXT, resultaatIfEmpty TEXT) RETURNS TEXT
DETERMINISTIC
BEGIN
  DECLARE resultaat TEXT;

  -- Trim en normaliseer spaties
  SET resultaat = TRIM(REGEXP_REPLACE(naamString, '[[:space:]]+', ' '));

  -- Betekenisloze waarden vervangen door lege string
  IF LOWER(resultaat) IN ('.', '..', '...', '-', 'n.t.b.', 'n.v.t.', 'nvt', 'nakijken', '?', '??', '???', 'nnb', 'nb', 'onbekend', 'xx', 'xxx', 'x.x.x.') THEN
    SET resultaat = '';
  END IF;

  -- Lege of ongeldige waarde vervangen door standaardresultaat
  IF COALESCE(TRIM(resultaat), '') = '' THEN
    SET resultaat = resultaatIfEmpty;
  END IF;

  RETURN resultaat;
END //

-- Uniformeer URL's naar https en verwijder trailing slash
DROP FUNCTION IF EXISTS normaliseer_url //
CREATE FUNCTION normaliseer_url(raw_url TEXT)
RETURNS TEXT
DETERMINISTIC
BEGIN
  DECLARE url TEXT;
  DECLARE domain TEXT;
  DECLARE path TEXT;
  DECLARE slash_pos INT;

  -- Trim spaces
  SET url = TRIM(raw_url);

  -- If empty or NULL, return as is
  IF url IS NULL OR url = '' THEN
    RETURN url;
  END IF;

  -- Normalize protocol case
  SET url = REPLACE(REPLACE(url, 'HTTP://', 'http://'), 'HTTPS://', 'https://');

  -- Remove existing protocol
  IF LEFT(url, 8) = 'https://' THEN
    SET url = SUBSTRING(url, 9);
  ELSEIF LEFT(url, 7) = 'http://' THEN
    SET url = SUBSTRING(url, 8);
  END IF;

  -- Remove trailing slash
  IF RIGHT(url, 1) = '/' THEN
    SET url = LEFT(url, LENGTH(url) - 1);
  END IF;

  -- Split domain and path
  SET slash_pos = LOCATE('/', url);
  IF slash_pos > 0 THEN
    SET domain = LOWER(SUBSTRING(url, 1, slash_pos - 1));
    SET path = SUBSTRING(url, slash_pos);
  ELSE
    SET domain = LOWER(url);
    SET path = '';
  END IF;

  -- Return normalized URL with https
  RETURN CONCAT('https://', domain, path);
END //

--
-- uniformeert voor cloud producten versienaam naar ‘Cloud’
--
DROP FUNCTION IF EXISTS interpreteer_pakketversie //
CREATE FUNCTION interpreteer_pakketversie(input TEXT, pakket_naam TEXT) RETURNS TEXT
DETERMINISTIC
BEGIN
  DECLARE resultaat TEXT;
  SET resultaat = input;

  IF LOWER(resultaat) IN ('online', 'n.v.t.', 'actueel') 
     OR LOWER(resultaat) LIKE '%portaal%'
     OR LOWER(resultaat) LIKE '%cloud%'
     OR LOWER(resultaat) LIKE '%saas%'
     OR LOWER(resultaat) LIKE '%geen%'
     OR LOWER(resultaat) LIKE '%web%'
     OR LOWER(resultaat) LIKE '%saas%' THEN
    SET resultaat = 'Cloud';

  ELSEIF LOWER(pakket_naam) LIKE '%saas%' 
     OR LOWER(pakket_naam) LIKE '%cloud%'
     OR LOWER(pakket_naam) LIKE '%portaal%' THEN
    SET resultaat = 'Cloud';
  END IF;

  RETURN resultaat;
END //

--
--  Splits beschrijvingen in een kort deel en een lang deel
--  - parameter met waarden 'kort', 'lang'
DROP FUNCTION IF EXISTS splits_beschrijving //
CREATE FUNCTION splits_beschrijving(
    beschrijving TEXT,
    type_beschrijving TEXT
)
RETURNS TEXT
DETERMINISTIC
BEGIN
    DECLARE volledige_lengte INT;
    DECLARE max_kort_lengte INT DEFAULT 255;
    DECLARE pos_newline INT;
    DECLARE pos_dot INT;
    DECLARE kort_deel TEXT;
    DECLARE lang_deel TEXT;
    DECLARE scheidingsteken_pos INT;
    

    -- Null controle
    IF beschrijving IS NULL OR LENGTH(TRIM(beschrijving)) = 0 THEN
        RETURN NULL;
    END IF;

-- Opschonen van de beschrijving
    SET volledige_lengte = LENGTH(beschrijving);

    SET beschrijving = REPLACE(beschrijving, ' - ', '\n- ');
    -- Reduceer meerdere spaties na - naar 1 spatie
    SET beschrijving = REGEXP_REPLACE(beschrijving, '-[ ]{2,}', '- ');
    SET beschrijving = REGEXP_REPLACE(beschrijving, '([0-9]+)\\) ', '\\1. ');
-- Vervang - aan begin van regel gevolgd door tab(s)/spaties
    SET beschrijving = REGEXP_REPLACE(beschrijving, '(^|\n)-[\t ]+', '\\1- ');
    SET beschrijving = standaardiseer_opsommingstekens (beschrijving);

    -- Als beschrijving korter is dan max_kort_lengte karakters
    IF volledige_lengte <= max_kort_lengte THEN
        CASE type_beschrijving
            WHEN 'kort' THEN RETURN beschrijving; 
            WHEN 'lang' THEN RETURN NULL;
        END CASE;
    END IF;
    
    -- Zoek scheidingstekens (newline heeft prioriteit)
    SET pos_newline = LOCATE(CHAR(10), beschrijving);
    SET pos_dot = LOCATE('. ', beschrijving);
    
    -- Bepaal welk scheidingsteken te gebruiken
    IF pos_newline > 0 AND pos_newline <= max_kort_lengte THEN 
        SET scheidingsteken_pos = pos_newline;
    ELSEIF pos_dot > 0 AND pos_dot <= max_kort_lengte THEN 
        SET scheidingsteken_pos = pos_dot;
    ELSE
        -- Geen scheidingsteken gevonden
        CASE type_beschrijving
            WHEN 'kort' THEN 
                -- Als geen scheidingsteken en > max_kort_lengte chars, geen korte versie
                RETURN NULL;
            WHEN 'lang' THEN 
                -- Hele tekst is lange versie
                RETURN beschrijving;
        END CASE;
    END IF;

    -- Split de tekst op het gevonden scheidingsteken en verwijder whitespace aan begin en eind
    IF scheidingsteken_pos > 0 THEN
        SET kort_deel = clean_trim_whitespace(SUBSTRING(beschrijving, 1, scheidingsteken_pos - 1));
        SET lang_deel = clean_trim_whitespace(SUBSTRING(beschrijving, scheidingsteken_pos + 1));
    END IF;

    IF lang_deel LIKE '- %' THEN
        SET kort_deel = NULL;
        SET lang_deel = beschrijving;
    END IF;

    -- Retourneer gewenste deel
    CASE type_beschrijving
        WHEN 'kort' THEN RETURN kort_deel;
        WHEN 'lang' THEN RETURN NULLIF(lang_deel, '');  -- Return NULL als lang_deel leeg is
    END CASE;
    
    RETURN NULL;
END//

-- Verwijdert voor- en achteraan staande witruimte en vervangt opsommingsbolletjes ('•' of '*') na witruimte door '- '.
DROP FUNCTION IF EXISTS standaardiseer_opsommingstekens //
CREATE FUNCTION standaardiseer_opsommingstekens(beschrijving TEXT)
RETURNS TEXT
DETERMINISTIC
BEGIN
  RETURN REGEXP_REPLACE(TRIM(beschrijving), '(^|[[:space:]]+)([•*])[[:space:]]+', '\\1- ');
END;
//

DROP FUNCTION IF EXISTS clean_trim_whitespace //
CREATE FUNCTION clean_trim_whitespace(input TEXT)
RETURNS TEXT
DETERMINISTIC
BEGIN
  DECLARE result TEXT;

  SET result = COALESCE(
    REGEXP_REPLACE(
      COALESCE( 
        REGEXP_REPLACE(COALESCE(input, ''), '^[[:space:]]+', '')
        , ''
      ), '[[:space:]]+$', ''
    ), ''
  );
  RETURN result;
END;
//

--
-- conversie naar SaaS en On-premise
-- 
DROP FUNCTION IF EXISTS cloudDienstverleningsmodel //
CREATE FUNCTION cloudDienstverleningsmodel(p_technologie TEXT)
RETURNS VARCHAR(255)
DETERMINISTIC
BEGIN
  RETURN CONCAT_WS(', '
    , IF(LOCATE('Dienst - Software as a Service (SAAS)', p_technologie) > 0, 'SaaS', NULL)
    , IF(LOCATE('On-premise', p_technologie) > 0, 'On-premises (self-managed)', NULL)
  );
END //
--
-- conversie naar GEMMA objectID van SaaS en On-premise
-- 
DROP FUNCTION IF EXISTS cloudDienstverleningsmodelGEMMA //
CREATE FUNCTION cloudDienstverleningsmodelGEMMA(p_technologie TEXT)
RETURNS VARCHAR(255)
DETERMINISTIC
BEGIN
  RETURN CONCAT_WS(', '
    , IF(LOCATE('Dienst - Software as a Service (SAAS)', p_technologie) > 0, '923290ab-8e22-46a5-bca3-7b8f496f4121', NULL)
    , IF(LOCATE('On-premise', p_technologie) > 0, 'cd244bb7-596f-493c-9859-e57b54b73af2', NULL) 
  );
END //


-- conversie gebruik statussen naar 1 aanbod status
--
-- alleen 'in gebruik' en 'uit te faseren' gebruiken
DROP FUNCTION IF EXISTS bepaal_status_aanbod //
CREATE FUNCTION bepaal_status_aanbod(statuslijst TEXT)
RETURNS VARCHAR(50)
DETERMINISTIC
BEGIN
  IF statuslijst LIKE '%In productie%' OR statuslijst LIKE 'Uit te faseren' THEN
    RETURN 'In gebruik';
  ELSE
    RETURN NULL;
  END IF;
END //

-- string clean voor concat
DROP FUNCTION IF EXISTS string_clean //
CREATE FUNCTION string_clean(nv TEXT)
RETURNS TEXT
DETERMINISTIC
BEGIN
  IF nv IS NULL OR TRIM(nv) = '' THEN
    RETURN NULL;
  END IF;
  RETURN TRIM(nv);
END;
//

DROP FUNCTION IF EXISTS vertaal_richting //
CREATE FUNCTION vertaal_richting(input VARCHAR(32))
RETURNS VARCHAR(32)
DETERMINISTIC
BEGIN
  DECLARE result VARCHAR(32);

  SET result = 
    CASE input
      WHEN 'left_to_right' THEN 'AnaarB'
      WHEN 'right_to_left' THEN 'BnaarA'
      WHEN 'bidirection'   THEN 'bi-directioneel'
      ELSE input -- of NULL, afhankelijk van wat je wilt voor onherkende waarden
    END;

  RETURN result;
END;
//

DELIMITER ;