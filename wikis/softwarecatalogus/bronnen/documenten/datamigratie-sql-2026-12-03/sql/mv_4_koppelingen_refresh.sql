--  =============================================================================
--  MATERIALIZED VIEW: mv_koppelingen
--  de csv_koppeling wordt gejoined met mv_pakketten
--  - originele_koppelingen wijzen naar pakketversies met pakketversie_id_org
--  - bij het maken van koppelingen worden de koppelingen aangemaakt met het genormaliseerde pakket
--
--  de koppelingen zijn net zoals externe pakketten geregistreerd door gemeenten en samenwerkingen
--  - maak een stable-uuid aanbodKoppelingenId
--  - gebruik het `connection_id` voor koppeling_gebruik_id
--  =============================================================================
-- 
     DROP TABLE IF EXISTS mv_koppelingen;

   CREATE TABLE mv_koppelingen AS (
               WITH koppeling_van AS (
                       SELECT koppeling.connection_id
                            , pakket.aanbod_geregistreerd_door
                            , pakket.leverancier_voorkeurnaam
                            , pakket.pakket_voorkeurnaam
                            , pakket.pakketversie_voorkeurnaam
                            , pakket.leverancier_id
                            , pakket.pakket_id
                            , pakket.pakketversie_id
                         FROM csv_koppelingen koppeling
                    LEFT JOIN mv_pakketten pakket ON koppeling.product_version_id_1 = pakket.pakketversie_id_org
                        WHERE 1 = 1
                          AND koppeling.product_version_id_1 != ''
                          AND pakket.pakketversie_id_org != ''
                              -- AND pakket.laatste_pakketversie = 1
                    )
                  , koppeling_naar AS (
                       SELECT koppeling.connection_id
                            , pakket.aanbod_geregistreerd_door
                            , pakket.leverancier_voorkeurnaam
                            , pakket.pakket_voorkeurnaam
                            , pakket.pakketversie_voorkeurnaam
                            , pakket.leverancier_id
                            , pakket.pakket_id
                            , pakket.pakketversie_id
                         FROM csv_koppelingen koppeling
                    LEFT JOIN node_external_component buitengemeentelijk ON koppeling.product_version_id_2 = buitengemeentelijk.uuid
                    LEFT JOIN mv_pakketten pakket ON koppeling.product_version_id_2 = pakket.pakketversie_id_org
                        WHERE 1 = 1
                          AND buitengemeentelijk.uuid IS NULL
                          AND koppeling.product_version_id_1 != ''
                          AND koppeling.product_version_id_2 != ''
                          AND pakket.pakketversie_id_org != ''
                              -- AND pakket.laatste_pakketversie = 1
                    )
                  , koppeling_buitengemeentelijk AS (
                       SELECT koppeling.connection_id
                            , 'buitengemeentelijk' AS aanbod_geregistreerd_door
                            , buitengemeentelijk.title
                            , buitengemeentelijk.field_guid
                         FROM csv_koppelingen koppeling
                         JOIN node_external_component buitengemeentelijk ON koppeling.product_version_id_2 = buitengemeentelijk.uuid
                        WHERE 1 = 1
                          AND koppeling.product_version_id_2 != ''
                    )
                  , koppeling_intermediair AS (
                       SELECT koppeling.connection_id
                            , pakket.aanbod_geregistreerd_door
                            , koppeling.product_version_name_intermediair
                            , koppeling.product_version_id_intermediair
                            , pakket.leverancier_voorkeurnaam
                            , pakket.pakket_voorkeurnaam
                            , pakket.pakketversie_voorkeurnaam
                            , pakket.leverancier_id
                            , pakket.pakket_id
                            , pakket.pakketversie_id
                         FROM csv_koppelingen koppeling
                    LEFT JOIN mv_pakketten pakket ON koppeling.product_version_id_intermediair = pakket.pakketversie_id_org
                        WHERE 1 = 1
                          AND koppeling.product_version_id_1 != ''
                          AND koppeling.product_version_id_2 != ''
                          AND pakket.pakketversie_id_org != ''
                              -- AND pakket.laatste_pakketversie = 1
                    )
             SELECT DISTINCT koppeling.connection_id AS koppeling_connection_id
                    -- 
                    --  ### todo: test of alle uuid wel uniek zijn gebleven

                  , stable_uuid (koppeling.connection_id) AS koppeling_gebruik_id
                  , stable_uuid (
                    CONCAT(
                    COALESCE(koppeling.connection_direction, 'connection_direction')
                  , COALESCE(van.pakket_id, 'van_pakket_id')
                  , COALESCE(intermediair.pakket_id, 'intermediair_pakket_id')
                  , COALESCE(naar.pakket_id, 'naar_pakket_id')
                  , COALESCE(buitengemeentelijk.field_guid, 'field_guid')
                    )
                    ) AS koppeling_aanbod_id
                    -- 
                    --  CONNECTION METADATA

                  , CASE
                              WHEN buitengemeentelijk.field_guid IS NULL THEN 'intern'
                              ELSE 'extern'
                    END AS koppeling_type
                  , koppeling.connection_state AS koppeling_connection_state
                  , DATE_FORMAT(STR_TO_DATE(NULLIF(koppeling.state_date, ''), '%d-%m-%y'), '%Y-%m-%d') AS koppeling_state_date
                  , koppeling.additionial_information AS koppeling_additionial_information
                  , koppeling.connection_direction AS koppeling_connection_direction
                    -- 
                    --  Information about the module die links wordt getoond

                  , van.aanbod_geregistreerd_door AS van_geregistreerd_door
                  , van.leverancier_voorkeurnaam AS van_leverancier_voorkeurnaam
                  , van.pakket_voorkeurnaam AS van_pakket_voorkeurnaam
                  , van.pakketversie_voorkeurnaam AS van_pakketversie_voorkeurnaam
                  , van.leverancier_id AS van_leverancier_id
                  , van.pakket_id AS van_pakket_id
                  , van.pakketversie_id AS van_pakketversie_id
                    -- 
                    --  Information about the module die rechts wordt getoond

                  , CASE
                              WHEN naar.aanbod_geregistreerd_door IS NOT NULL THEN naar.aanbod_geregistreerd_door
                              ELSE buitengemeentelijk.aanbod_geregistreerd_door
                    END AS naar_geregistreerd_door
                  , naar.leverancier_voorkeurnaam AS naar_leverancier_voorkeurnaam
                  , naar.pakket_voorkeurnaam AS naar_pakket_voorkeurnaam
                  , naar.pakketversie_voorkeurnaam AS naar_pakketversie_voorkeurnaam
                  , buitengemeentelijk.title AS buitengemeentelijk_title
                  , buitengemeentelijk.field_guid AS buitengemeentelijk_field_guid
                  , naar.leverancier_id AS naar_leverancier_id
                  , naar.pakket_id AS naar_pakket_id
                  , naar.pakketversie_id AS naar_pakketversie_id
                    -- 
                    --  Information about standards , protocols

                  , koppeling.connection_protocol AS koppeling_connection_protocol
                  , koppeling.norm_version AS koppeling_norm_version
                  , node_norm_version.field_guid AS koppeling_norm_version_id 
                    -- 
                    --  and intermediary components

                  , intermediair.aanbod_geregistreerd_door AS intermediair_geregistreerd_door
                  , intermediair.leverancier_voorkeurnaam AS intermediair_leverancier_voorkeurnaam
                  , intermediair.pakket_voorkeurnaam AS intermediair_pakket_voorkeurnaam
                  , intermediair.pakketversie_voorkeurnaam AS intermediair_pakketversie_voorkeurnaam
                  , intermediair.leverancier_id AS intermediair_leverancier_id
                  , intermediair.pakket_id AS intermediair_pakket_id
                  , intermediair.pakketversie_id AS intermediair_pakketversie_id
                    -- 
                    --  Information about which organization registered this connection

                  , koppeling.organisation AS koppeling_organisation
                  , koppeling.organisation_id AS koppeling_organisation_id
                  , koppeling.samenwerking AS koppeling_samenwerking
                  , koppeling.samenwerking_id AS koppeling_samenwerking_id
               FROM csv_koppelingen koppeling
          LEFT JOIN koppeling_van van ON koppeling.connection_id = van.connection_id
          LEFT JOIN koppeling_naar naar ON koppeling.connection_id = naar.connection_id
          LEFT JOIN koppeling_buitengemeentelijk buitengemeentelijk ON koppeling.connection_id = buitengemeentelijk.connection_id
          LEFT JOIN koppeling_intermediair intermediair ON koppeling.connection_id = intermediair.connection_id
          LEFT JOIN node_norm_version ON koppeling.norm_version_id = node_norm_version.uuid
              WHERE 1 = 1
                    --      AND van.aanbod_geregistreerd_door = 'leverancier'
                    --      AND ((naar.aanbod_geregistreerd_door IN ('buitengemeentelijk', 'leverancier'))
                    --  OR (buitengemeentelijk.field_guid IS NOT NULL))
          );

   CREATE INDEX idx_koppeling_gebruik_id ON mv_koppelingen (koppeling_gebruik_id (36));

   CREATE INDEX idx_koppeling_aanbod_id ON mv_koppelingen (koppeling_aanbod_id (36));