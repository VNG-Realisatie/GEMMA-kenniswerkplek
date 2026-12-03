--  Compliancy
--  compliancy van de laatste pakketversie wordt overgenomen als de compliancy van het pakket
--    => selecteer de compliancy van de laatste pakketversie
-- 
     WITH pakkettenCompliancy AS (
             SELECT p.pakket_id
                  , p.pakketversie_id
                  , p.leverancier_id
                  , p.pakket_voorkeurnaam
                  , p.pakketversie_id_org
                  , c.pakket_naam
                  , c.ondersteuning_standaardversie_id
                  , c.ondersteuning_standaardversie
                  , c.compliancy_indicated
                  , c.testrapport_url
                  , p.mutatiedatum_pakketversie
                  , p.datum_pakketversie_geregistreerd
               FROM mv_pakketten p
               JOIN csv_leveranciers_compliancy c ON p.pakketversie_id_org = c.pakketversie_id
              WHERE 1 = 1
                AND p.laatste_pakketversie = 1
                AND c.ondersteuning_standaardversie_id <> ''
--                  niet meer ondersteunde standaarden weglaten
				AND c.ondersteuning_standaardversie_id NOT IN (
				    '3b4f4757-59d4-4f93-bb36-849ffc17077a', -- StUF Geo IMGeo (actueel)
				    '94839637-0a98-486f-a85a-694fd438f8e6', -- Samenwerken (actueel)
				    'a28ce566-8955-4c8b-bc98-7d44e1b4d86e',
				    'c2eded21-8db0-11e3-67ab-0050568a6153'  -- StUF LVBAG 2.06
					)
          )
   SELECT stable_uuid (CONCAT(pakket_id, ondersteuning_standaardversie_id)) AS id
        , ondersteuning_standaardversie_id AS standaardversie
        , ondersteuning_standaardversie AS _standaardversie
          --
          -- als de testrapport_url wijst naar www.softwarecatalogus.nl, dan bestand ophalen en in nieuwe SWC bewaren. Link naar nieuwe locatie maken

        , normaliseer_url (testrapport_url) AS testrapportLink
        , compliancy_indicated AS ondersteuningIndicatie
        , mutatiedatum_pakketversie AS _mutatiedatum_pakketversie
        , pakket_naam AS _pakket_naam
        , pakket_id AS module
        , leverancier_id AS '@self.organisation'
        , datum_pakketversie_geregistreerd AS `@self.created`
     FROM pakkettenCompliancy
    WHERE 1 = 1
          --       AND compliancy_indicated = 'j'
 ORDER BY pakket_id
        , ondersteuning_standaardversie_id;