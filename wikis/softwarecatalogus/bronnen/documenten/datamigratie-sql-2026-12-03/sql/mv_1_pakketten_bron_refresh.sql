--  =============================================================================
--  MATERIALIZED VIEW: mv_pakketten_bron
--  Combineert leverancier aanbod met gemeente gebruik externe pakketten
--
--  de view combineert door leveranciers geregistreerde pakketten ( aanbod ) met
--  de door gemeenten geregistreerde externe pakketten ( gebruik )
--  externe pakketten moeten worden ontdubbeld en aanbod id's krijgen
--  - bestaand aanbod
--  - - matchen leverancier en pakket
--  - - matchen versies ( want gebruik wijst naar versie )
--  - - => aanpassing versielijst van leverancier naar versie 'Cloud'
--  - - => toevoegen ontbrekende versies ( risico op dubbeling )
--  - niet bestaand aanbod
--  - - genereren aanbod id's voor leverancier , pakket en versies
--  - - aanmaken organisatie voor leverancier
--  - - aanmaken module op basis van genormaliseerde pakket
--  - - aanmaken moduleversie op basis van genormaliseerde pakket
--  - - aanmaken product met set van modulen op gegroeperde productpagina URL
--  - minder spreiding in naam met de functies normaliseer_naam en interpreteer_versie
--  - krijgen een stable_uuid afgeleid van de naam van de
--  ### Wens kwetsbaarheden: matchen op NIST CVE lijst als canonnical names
--
--  wijzigingen
--    van view naar direct table aanmaak voor performance bij refresh mv_pakketten_bron
--    toevoegen kolom aanbod_geregistreerd_door 
--
--  =============================================================================
     DROP TABLE IF EXISTS mv_pakketten_bron;


   CREATE TABLE mv_pakketten_bron AS (
               WITH timestamp_pakket_geregistreerd AS (
                       SELECT `uuid`
                            , MIN(created) AS timestamp_pakket_geregistreerd
                         FROM node_software_product
                     GROUP BY `uuid`
                    )
                  , timestamp_pakketversie_geregistreerd AS (
                       SELECT `uuid`
                            , MAX(CHANGED) AS timestamp_pakketversie_geregistreerd
                         FROM node_software_product_version
                     GROUP BY `uuid`
                    )
                  , leverancier_pakketten_normalized AS (
                       SELECT p.swc_export_id
                            , p.leverancier_naam
                            , p.pakket_naam
                            , p.pakketversie_naam
                            , p.pakket_beschrijving
                            , p.pakket_url_productpagina
                            , p.pakketversie_status
                            , p.pakketversie_beschrijving
                            , p.start_ontwikkeling
                            , p.start_test
                            , p.start_distributie
                            , p.referentiecomponenten_leverancier
                            , p.referentiecomponenten_leverancier_uuid
                            , p.referentiecomponenten_gemeente
                            , p.referentiecomponenten_gemeente_uuid
                            , p.pakket_aantal_gemeenten
                            , p.pakketversie_aantal_gemeenten
                            , p.pakketversie_ondersteunde_technologieën
                            , p.ondersteuning_standaardversies
                            , p.mutatiedatum_pakket
                            , p.mutatiedatum_pakketversie
                            , p.leverancier_id
                            , p.pakket_id
                            , p.pakketversie_id
                            , p.pakketversie_id_fout
                            , p.referentiecomponent_id_leverancier
                            , p.export_timestamp
                            , p.referentiecomponenten_id_gemeente
                            , p.pakketversie_ondersteunde_technologien
                            , p.leverancier_naam AS leverancier_voorkeurnaam
                            , p.pakket_naam AS pakket_voorkeurnaam
                            , p.pakketversie_naam AS pakketversie_voorkeurnaam
                            , node_p.timestamp_pakket_geregistreerd
                            , node_pv.timestamp_pakketversie_geregistreerd
                         FROM csv_leveranciers_pakketten p
                    LEFT JOIN timestamp_pakket_geregistreerd node_p ON p.pakket_id = node_p.uuid
                    LEFT JOIN timestamp_pakketversie_geregistreerd node_pv ON p.pakketversie_id = node_pv.uuid
                    )
                  , datum_extern_pakket_geregistreerd AS (
                       SELECT `uuid`
                            , MIN(created) AS timestamp_pakket_geregistreerd
                            , MAX(CHANGED) AS timestamp_pakketversie_geregistreerd
                         FROM node_external_product
                     GROUP BY `uuid`
                    )
                  , externe_pakketten_normalized AS (
                       SELECT p.swc_export_id
                            , p.gemeente_id
                            , p.gemeente_naam
                            , p.gemeente_cbs
                            , p.samenwerking_id
                            , p.samenwerking
                            , p.samenwerking_gemeente_id
                            , p.gebruik_status
                            , p.gebruik_datum_ingang_status
                            , p.leverancier_naam
                            , p.pakket_id
                            , p.pakket_naam
                            , p.pakket_versie
                            , p.referentiecomponenten_id
                            , p.referentiecomponenten_naam
                            , p.export_timestamp
                            , normaliseer_naam (p.leverancier_naam, 'onbekend') AS leverancier_voorkeurnaam
                            , normaliseer_naam (p.pakket_naam, 'onbekend') AS pakket_voorkeurnaam
                            , interpreteer_pakketversie (normaliseer_naam (p.pakket_versie, 'onbekend'), p.pakket_naam) AS pakketversie_voorkeurnaam
                            , node.timestamp_pakket_geregistreerd
                            , node.timestamp_pakketversie_geregistreerd
                         FROM csv_externe_pakketten p
                    LEFT JOIN datum_extern_pakket_geregistreerd node ON p.pakket_id = node.uuid
                    )
                  , leverancier_pakketten AS (
                    --  =============================================================================
                    --  LEVERANCIER PAKKETTEN ( AANBOD )
                    --  Door leveranciers geregistreerd
                    --  =============================================================================
                       SELECT DISTINCT
                              --
                              -- Originele namen
                              leverancier_naam
                            , pakket_naam
                            , pakketversie_naam
                              --
                              -- Genormaliseerde namen

                            , leverancier_voorkeurnaam
                            , pakket_voorkeurnaam
                            , pakketversie_voorkeurnaam
                              --
                              -- originele ID's voor relaties met andere tabellen

                            , 'leverancier' AS aanbod_geregistreerd_door
                            , leverancier_id AS leverancier_id_org
                            , pakket_id AS pakket_id_org
                            , pakketversie_id AS pakketversie_id_org
                              --
                              -- Pakketgegevens

                            , pakket_url_productpagina
                            , pakket_beschrijving
                            , pakketversie_beschrijving
                              --
                              -- Tijdlijn gegevens

                            , pakketversie_status
                            , DATE_FORMAT(STR_TO_DATE(NULLIF(start_ontwikkeling, ''), '%d-%m-%y'), '%Y-%m-%d') AS start_ontwikkeling
                            , DATE_FORMAT(STR_TO_DATE(NULLIF(start_test, ''), '%d-%m-%y'), '%Y-%m-%d') AS start_test
                            , DATE_FORMAT(STR_TO_DATE(NULLIF(start_distributie, ''), '%d-%m-%y'), '%Y-%m-%d') AS start_distributie
                              --
                              -- Referentiecomponenten

                            , referentiecomponenten_leverancier
                            , referentiecomponent_id_leverancier
                              --
                              -- Technische gegevens

                            , ondersteuning_standaardversies
                            , pakketversie_ondersteunde_technologien
                            , DATE_FORMAT(STR_TO_DATE(NULLIF(mutatiedatum_pakket, ''), '%d-%m-%y'), '%Y-%m-%d') AS mutatiedatum_pakket
                            , DATE_FORMAT(STR_TO_DATE(NULLIF(mutatiedatum_pakketversie, ''), '%d-%m-%y'), '%Y-%m-%d') AS mutatiedatum_pakketversie
                            , timestamp_pakket_geregistreerd
                            , timestamp_pakketversie_geregistreerd
                         FROM leverancier_pakketten_normalized
                    )
                    --  =============================================================================
                    --  EXTERNE PAKKETTEN ( GEBRUIK )
                    --  Door gemeenten en samenwerkingen geregistreerde pakketten
                    --  =============================================================================

                  , externe_pakketten AS (
                       SELECT DISTINCT
                              --
                              --  Originele namen 
                              leverancier_naam
                            , pakket_naam
                            , pakket_versie AS pakketversie_naam
                              --
                              --  Genormaliseerde namen

                            , leverancier_voorkeurnaam
                            , pakket_voorkeurnaam
                            , pakketversie_voorkeurnaam
                              -- originele ID's 
                              --

                            , 'extern pakket' AS aanbod_geregistreerd_door
                            , pakket_id AS leverancier_id_org
                            , pakket_id AS pakket_id_org
                            , pakket_id AS pakketversie_id_org
                              --  Pakketgegevens ( niet beschikbaar voor externe pakketten )

                            , NULL AS pakket_url_productpagina
                            , NULL AS pakket_beschrijving
                            , NULL AS pakketversie_beschrijving
                              --  
                              -- gebruikstatus omzetten naar een pakketversie_status
                              --

                            , bepaal_status_aanbod (string_clean (gebruik_status)) AS pakketversie_status
                            , NULL AS start_ontwikkeling
                            , NULL AS start_test
                            , NULL AS start_distributie
                              --  Referentiecomponenten ( gebruik externe namen ) 

                            , referentiecomponenten_naam AS referentiecomponenten_leverancier
                            , referentiecomponenten_id AS referentiecomponent_id_leverancier
                              --  Technische details ( niet beschikbaar ) 

                            , NULL AS ondersteuning_standaardversies
                            , NULL AS pakketversie_ondersteunde_technologien
                            , DATE_FORMAT(STR_TO_DATE(NULLIF(gebruik_datum_ingang_status, ''), '%d-%m-%y'), '%Y-%m-%d') AS mutatiedatum_pakket
                            , DATE_FORMAT(STR_TO_DATE(NULLIF(gebruik_datum_ingang_status, ''), '%d-%m-%y'), '%Y-%m-%d') AS mutatiedatum_pakketversie
                            , timestamp_pakket_geregistreerd
                            , timestamp_pakketversie_geregistreerd
                         FROM externe_pakketten_normalized
                    )
                  , pakketten AS (
                       SELECT *
                         FROM leverancier_pakketten
                        UNION
                       SELECT *
                         FROM externe_pakketten
                    )
             SELECT
                    --
                    -- Originele namen
                    leverancier_naam
                  , pakket_naam
                  , pakketversie_naam
                    --
                    -- Genormaliseerde namen

                  , leverancier_voorkeurnaam
                  , pakket_voorkeurnaam
                  , pakketversie_voorkeurnaam
                    --
                    -- Datum laatste wijziging op pakketniveau

                  , mutatiedatum_pakket
                  , mutatiedatum_pakketversie
                    --
                    -- originele ID's voor relaties met andere tabellen

                  , aanbod_geregistreerd_door
                  , leverancier_id_org
                  , pakket_id_org
                  , pakketversie_id_org
                    --
                    -- Pakketgegevens

                  , pakket_url_productpagina
                  , pakket_beschrijving
                  , pakketversie_beschrijving
                    --
                    -- Tijdlijn gegevens

                  , pakketversie_status
                  , start_ontwikkeling
                  , start_test
                  , start_distributie
                  , NULL AS start_einde_ondersteuning
                    --
                    -- Referentiecomponenten

                  , referentiecomponenten_leverancier
                  , referentiecomponent_id_leverancier
                    --
                    -- Technische gegevens

                  , ondersteuning_standaardversies
                  , pakketversie_ondersteunde_technologien
                  , 'Applicatie' AS `type`
                  , CONCAT(DATE_FORMAT(FROM_UNIXTIME(timestamp_pakket_geregistreerd), '%Y-%m-%dT%H:%i:%s'), '+00:00') AS datum_pakket_geregistreerd
                  , CONCAT(DATE_FORMAT(FROM_UNIXTIME(timestamp_pakketversie_geregistreerd), '%Y-%m-%dT%H:%i:%s'), '+00:00') AS datum_pakketversie_geregistreerd
               FROM pakketten
           ORDER BY leverancier_voorkeurnaam
                  , pakket_voorkeurnaam
                  , pakketversie_voorkeurnaam
          );
