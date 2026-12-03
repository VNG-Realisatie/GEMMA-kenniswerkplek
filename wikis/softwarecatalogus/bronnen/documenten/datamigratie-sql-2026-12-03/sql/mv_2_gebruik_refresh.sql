--  =============================================================================
--  MATERIALIZED VIEW: mv_gebruik
--  Selecteren van het gebruik van pakketten door gemeenten en samenwerkingsverbanden
--  bepalen door welke organisatie het gebruik is geregistreerd
--
--  brondata: Gebaseerd op csv_gemeenten_applicatieportfolio
--  =============================================================================
     DROP TABLE IF EXISTS mv_gebruik;

   CREATE TABLE mv_gebruik AS (
               WITH portfolio AS (
                       SELECT swc_export_id
                            , pakket_id AS portfolio_pakket_id
                            , pakketversie_id AS portfolio_pakketversie_id
                            , samenwerking_id
                            , samenwerking_gemeente_id
                            , gemeente_id
                            , gemeente_naam
                            , samenwerking
                              --  relaties gebruikt voor GEMMA
                              --  ### todo gebruiktVoorReferentiecomponenten van laatste pakketversie als pakket deze niet heeft

                            , referentiecomponenten_naam AS referentiecomponenten_gebruik
                            , referentiecomponenten_id AS referentiecomponenten_id_gebruik
                              --  , NULL AS gebruiktVoorTechnologiecomponenten

                            , pakketversie_gebruik_technologie
                            , string_clean (DATE_FORMAT(STR_TO_DATE(NULLIF(portfolio.gebruik_datum_ingang_status, ''), '%d-%m-%y'), '%Y-%m-%d')) AS datum_gebruik_status
                            , string_clean (portfolio.gebruik_status) AS gebruik_status
                            , string_clean (DATE_FORMAT(STR_TO_DATE(NULLIF(portfolio.mutatiedatum_applicatieportfolio, ''), '%d-%m-%y'), '%Y-%m-%d')) AS mutatiedatum_applicatieportfolio
                            , gebruik_omschrijving AS interneAantekening
                         FROM csv_gemeenten_applicatieportfolio portfolio
                        WHERE 1 = 1
                          AND NOT (
                              samenwerking_id = ''
                          AND gemeente_id = ''
                              )
                          AND NOT (
                              pakket_id = ''
                          AND pakketversie_id = ''
                              )
                          AND pakket_id <> ''
                              -- 
                              -- pakkettenGebruik wordt toegekent aan:
                              --   gebruik_geregistreerd_door: de organisatie die het gebruik heeft geregistreerd
                              --   afnemer: de organisatie die het pakket gebruikt
                              --
                    )
                  , gemeenteGebruik AS (
                    --   geregistreerd door gemeente, gebruik door gemeente
                    --       - samenwerking is leeg, gemeente is gevuld
                       SELECT *
                            , gemeente_id AS afnemer
                            , NULL AS deelnemers
                            , 'Gemeente' AS gebruik_geregistreerd_door_type
                            , gemeente_id AS gebruik_geregistreerd_door
                         FROM portfolio
                        WHERE 1 = 1
                          AND samenwerking_id = ''
                          AND gemeente_id <> ''
                    )
                  , deelnemerGebruik AS (
                    --   geregistreerd door samenwerking, gebruik door deelnemers
                    --       - samenwerking is gevuld, gemeente is gevuld
                       SELECT *
                            , gemeente_id AS afnemer
                            , samenwerking_gemeente_id AS deelnemers
                            , 'Samenwerking' AS gebruik_geregistreerd_door_type
                            , samenwerking_id AS gebruik_geregistreerd_door
                         FROM portfolio
                        WHERE 1 = 1
                          AND samenwerking_id <> ''
                          AND gemeente_id <> ''
                    )
                  , samenwerkingGebruik AS (
                    --   geregistreerd door samenwerking, gebruik door samenwerking
                    --       - samenwerking is gevuld, gemeente is leeg
                       SELECT *
                            , samenwerking_id AS afnemer
                            , NULL AS deelnemers
                            , 'Samenwerking' AS gebruik_geregistreerd_door_type
                            , samenwerking_id AS gebruik_geregistreerd_door
                         FROM portfolio
                        WHERE 1 = 1
                          AND samenwerking_id <> ''
                          AND gemeente_id = ''
                    )
                  , organisatieGebruik AS (
                       SELECT *
                         FROM gemeenteGebruik
                        UNION
                       SELECT *
                         FROM deelnemerGebruik
                        UNION
                       SELECT *
                         FROM samenwerkingGebruik
                    )
             SELECT portfolio_pakket_id
                  , portfolio_pakketversie_id
                  , swc_export_id
                  , gemeente_naam
                  , samenwerking
                  , referentiecomponenten_gebruik
                  , referentiecomponenten_id_gebruik
                  , pakketversie_gebruik_technologie
                  , datum_gebruik_status
                  , gebruik_status
                  , mutatiedatum_applicatieportfolio
                  , interneAantekening
                  , samenwerking_id
                  , samenwerking_gemeente_id
                  , gemeente_id
                  , afnemer
                  , deelnemers
                  , gebruik_geregistreerd_door_type
                  , gebruik_geregistreerd_door
               FROM organisatieGebruik
           ORDER BY afnemer
                  , samenwerking
          );

   CREATE INDEX idx_portfolio_pakket_id ON mv_gebruik (portfolio_pakket_id (36));

   CREATE INDEX idx_portfolio_pakketversie_id ON mv_gebruik (portfolio_pakketversie_id (36));