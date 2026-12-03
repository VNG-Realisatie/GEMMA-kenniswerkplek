--  =============================================================================
--  koppelingen
--  - selecteer koppelingen gegroepeerd op koppeling_aanbod_id
--  - koppeling_aanbod_id is de stable-uuid voor de koppeling met vanA modules, naarB modules, intermediair en richting
--  - gebruik de mv_koppelingen als bron met pakketversies
--  =============================================================================
     WITH aanbod_koppelingen AS (
             SELECT koppeling_aanbod_id
                  , GROUP_CONCAT(DISTINCT string_clean (koppeling_samenwerking) SEPARATOR ', ') AS samenwerking_lijst
                  , GROUP_CONCAT(DISTINCT string_clean (koppeling_organisation) SEPARATOR ', ') AS organisation_lijst
        , bepaal_status_aanbod (GROUP_CONCAT(DISTINCT string_clean (koppeling_connection_state) SEPARATOR ', ')) AS `status`
                  , CASE
                              WHEN GROUP_CONCAT(DISTINCT string_clean (koppeling_samenwerking_id)) != '' THEN MAX(koppeling_samenwerking_id)
                              WHEN GROUP_CONCAT(DISTINCT string_clean (koppeling_organisation_id)) != '' THEN MAX(koppeling_organisation_id)
                              ELSE NULL
                    END AS organisatieRegistreertPlaatsvervangend
               FROM mv_koppelingen
              WHERE 1 = 1
                    --  AND naar_geregistreerd_door != 'extern pakket'
           GROUP BY koppeling_aanbod_id
          )
   SELECT koppeling.koppeling_aanbod_id AS id
          -- 
          --  CONNECTION METADATA

        , MIN(koppeling_type) AS `type`
        , MIN(koppeling_type) AS koppelingType
        , COUNT(koppeling_gebruik_id) AS _aantalGebruik
          --
          --  convert gebruik status naar aanbod status
        , aanbod_koppelingen.status
        , GROUP_CONCAT(DISTINCT string_clean (koppeling_connection_state) SEPARATOR ', ') AS _koppeling_gebruik_statussen
        , CASE
                    WHEN aanbod_koppelingen.status  = 'In gebruik' THEN MIN(koppeling_state_date)
                    ELSE NULL
          END AS datumInGebruik
        , NULL AS datumInOntwikkeling
        , NULL AS datumEindeOndersteuning
        -- koppeling_additionial_information niet gebruiken. Deze bevat de gebruiksomschrijving van de gemeente
        , NULL AS beschrijvingKort
        , NULL AS beschrijvingLang
        , vertaal_richting (MIN(koppeling_connection_direction)) AS gegevensuitwisselingRichting
          --
          --  van module

        , MIN(van_geregistreerd_door) AS _van_geregistreerd_door
        , MIN(van_leverancier_voorkeurnaam) AS _van_leverancier_voorkeurnaam
        , MIN(van_pakket_voorkeurnaam) AS _van_pakket_voorkeurnaam
        , MIN(van_pakket_id) AS moduleA
          --
          --  naar module

        , MIN(naar_geregistreerd_door) AS _naar_geregistreerd_door
        , MIN(naar_leverancier_voorkeurnaam) AS _naar_leverancier_voorkeurnaam
        , MIN(naar_pakket_voorkeurnaam) AS _naar_pakket_voorkeurnaam
        , MIN(naar_pakket_id) AS moduleB
        , MIN(buitengemeentelijk_title) AS _buitengemeentelijkVoorzieningNaam
        , MIN(buitengemeentelijk_field_guid) AS buitengemeentelijkVoorziening
          --
          --  Standaarden en gegevensuitwisseling

        , GROUP_CONCAT(
          DISTINCT string_clean (koppeling_norm_version)
           ORDER BY koppeling_norm_version SEPARATOR ', '
          ) AS _standaardversies
        , GROUP_CONCAT(
          DISTINCT string_clean (koppeling_norm_version_id)
           ORDER BY koppeling_norm_version_id SEPARATOR ', '
          ) AS standaardversies
        , GROUP_CONCAT(
          DISTINCT string_clean (intermediair_pakket_voorkeurnaam)
           ORDER BY intermediair_pakket_voorkeurnaam SEPARATOR ', '
          ) AS _gerealiseerdMetIntermediairModuleNaam
        , GROUP_CONCAT(
          DISTINCT string_clean (intermediair_pakket_id)
           ORDER BY intermediair_pakket_id SEPARATOR ', '
          ) AS gerealiseerdMetIntermediairModule
        , MIN(koppeling_connection_protocol) AS transportprotocol
        , NULL AS gegevensuitwisselingVanBedrijfsobjecten
        , aanbod_koppelingen.samenwerking_lijst AS _koppeling_samenwerkingen
        , aanbod_koppelingen.organisation_lijst AS _koppeling_gemeenten
          --
          --  ### todo: meerdere plaatsvervangende organisatie. bij voorkeur meest actieve

        , CASE
                    WHEN koppeling_samenwerking_id <> '' THEN 'Samenwerking'
                    ELSE 'Gemeente'
          END AS geregistreerd_door
        , organisatieRegistreertPlaatsvervangend AS `@self.organisation`
        , CASE
                    WHEN MIN(koppeling_state_date) IS NOT NULL THEN CONCAT(MIN(koppeling_state_date), 'T00:00:00+00:00')
                    ELSE '2025-01-01T00:00:00+00:00'
          END AS `@self.created`
     FROM mv_koppelingen koppeling
LEFT JOIN aanbod_koppelingen  ON koppeling.koppeling_aanbod_id = aanbod_koppelingen.koppeling_aanbod_id
 GROUP BY koppeling.koppeling_aanbod_id
 ORDER BY id;