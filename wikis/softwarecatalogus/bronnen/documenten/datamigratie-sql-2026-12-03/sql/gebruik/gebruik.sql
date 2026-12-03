--  gebruik van modules, moduleversies en koppelingen
     WITH pakketten AS (
             SELECT leverancier_voorkeurnaam
                  , pakket_voorkeurnaam
                  , pakketversie_voorkeurnaam
                  , pakket_id_org
                  , pakketversie_id_org
                    -- 
                    --  ID's voor nieuwe SWC

                  , leverancier_id
                  , pakket_id
                  , pakketversie_id
                  , laatste_pakketversie
                  , mutatiedatum_pakketversie
               FROM mv_pakketten
          )
        , pakketGebruik AS (
          --  dit zijn de pakketten die in gebruik zijn zonder specifieke versie
          -- gelinkt met de laatste pakketversie van de pakketten
             SELECT *
               FROM mv_gebruik og
          LEFT JOIN pakketten ON og.portfolio_pakket_id = pakketten.pakket_id_org
              WHERE 1 = 1
                    -- AND og.portfolio_pakketversie_id = ''
                AND pakketten.laatste_pakketversie = 1
          )
        , pakketversieGebruik AS (
          --  dit zijn de pakketten die in gebruik met een specifieke versie
             SELECT *
               FROM mv_gebruik og
          LEFT JOIN pakketten ON og.portfolio_pakketversie_id = pakketten.pakketversie_id_org
              WHERE 1 = 1
                AND og.portfolio_pakketversie_id <> ''
          )
          --    SELECT *
          --      FROM pakketGebruik
          -- UNION ALL
          --    SELECT *
          --      FROM pakketversieGebruik

        , pakket_en_pakketversieGebruik AS (
             SELECT *
               FROM pakketGebruik
          UNION ALL
             SELECT *
               FROM pakketversieGebruik
          )
        , gebruik AS (
             SELECT *
                  , ROW_NUMBER() OVER (
                    PARTITION BY afnemer
                            , gebruik_geregistreerd_door
                            , pakket_id
                     ORDER BY mutatiedatum_applicatieportfolio DESC
                    ) AS laatste_portfolio_pakketversie
               FROM pakket_en_pakketversieGebruik
          )
          --
          -- omzetten gebruik van pakketten en pakketversies naar modules en moduleversies
          --  - producten worden niet omgezet. Deze zijn vindbaar via het aanbod, maar het gebruikt cloudDienstverleningsmodel zou wel bij productGebruik horen. 
          --  - neem laatst gebruikte pakketversie voor referentiecomponentnen en cloudDienstverleningsmodel

        , moduleGebruik AS (
             SELECT stable_uuid (CONCAT(afnemer, gebruik_geregistreerd_door, pakket_id)) AS id
                  , pakket_id AS module
                  , NULL AS dienst
                  , NULL AS product
                  , NULL AS moduleVersie
                  , NULL AS koppeling
                  , gebruik_status AS `status`
                    --        , datum_gebruik_status AS startDatumVerwerving

                  , CASE gebruik_status
                              WHEN 'Gepland' THEN datum_gebruik_status
                              ELSE NULL
                    END AS startDatumGepland
                  , CASE gebruik_status
                              WHEN 'In productie' THEN datum_gebruik_status
                              ELSE NULL
                    END AS startDatumInProductie
                  , CASE gebruik_status
                              WHEN 'Uit te faseren' THEN datum_gebruik_status
                              ELSE NULL
                    END AS startDatumUitTeFaseren
                  , CASE gebruik_status
                              WHEN 'Uitgefaseerd' THEN datum_gebruik_status
                              ELSE NULL
                    END AS startDatumUitGefaseerd
                  , cloudDienstverleningsmodel (pakketversie_gebruik_technologie) AS cloudDienstverleningsmodel
                  , interneAantekening
                  , referentiecomponenten_id_gebruik AS gebruiktVoorReferentiecomponenten
                  , deelnemers
                  , NULL AS contactpersoon
                  , afnemer
                  , gebruik_geregistreerd_door AS `@self.organisation`
               FROM gebruik
              WHERE 1 = 1
                    -- AND portfolio_pakketversie_id = ''
                AND pakket_id <> ''
                AND laatste_portfolio_pakketversie = 1
           ORDER BY afnemer
          )
        , moduleversieGebruik AS (
             SELECT stable_uuid (CONCAT(afnemer, gebruik_geregistreerd_door, pakketversie_id)) AS id
                  , NULL AS module
                  , NULL AS dienst
                  , NULL AS product
                  , pakketversie_id AS moduleVersie
                  , NULL AS koppeling
                  , gebruik_status AS `status`
                    --        , datum_gebruik_status AS startDatumVerwerving

                  , CASE gebruik_status
                              WHEN 'Gepland' THEN datum_gebruik_status
                              ELSE NULL
                    END AS startDatumGepland
                  , CASE gebruik_status
                              WHEN 'In productie' THEN datum_gebruik_status
                              ELSE NULL
                    END AS startDatumInProductie
                  , CASE gebruik_status
                              WHEN 'Uit te faseren' THEN datum_gebruik_status
                              ELSE NULL
                    END AS startDatumUitTeFaseren
                  , CASE gebruik_status
                              WHEN 'Uitgefaseerd' THEN datum_gebruik_status
                              ELSE NULL
                    END AS startDatumUitGefaseerd
                  , NULL AS cloudDienstverleningsmodel
                  , NULL AS interneAantekening
                  , NULL AS gebruiktVoorReferentiecomponenten
                  , deelnemers
                  , NULL AS contactpersoon
                  , afnemer
                  , gebruik_geregistreerd_door AS `@self.organisation`
               FROM gebruik
              WHERE 1 = 1
                AND portfolio_pakketversie_id <> ''
                AND pakketversie_id <> ''
           ORDER BY afnemer
          )
        , koppelingGebruik AS (
          --  dit zijn de koppelingen in hetzelfde format
          -- koppeling_gebruik_id wijst naar originele koppelingen
             SELECT koppeling_gebruik_id AS id
                  , NULL AS module
                  , NULL AS dienst
                  , NULL AS product
                  , NULL AS moduleVersie
                  , koppeling_aanbod_id AS koppeling
                  , koppeling_connection_state AS `status`
                    --        , datum_gebruik_status AS startDatumVerwerving

                  , CASE koppeling_connection_state
                              WHEN 'Gepland' THEN koppeling_state_date
                              ELSE NULL
                    END AS startDatumGepland
                  , CASE koppeling_connection_state
                              WHEN 'In productie' THEN koppeling_state_date
                              ELSE NULL
                    END AS startDatumInProductie
                  , CASE koppeling_connection_state
                              WHEN 'Uit te faseren' THEN koppeling_state_date
                              ELSE NULL
                    END AS startDatumUitTeFaseren
                  , CASE koppeling_connection_state
                              WHEN 'Uitgefaseerd' THEN koppeling_state_date
                              ELSE NULL
                    END AS startDatumUitGefaseerd
                  , NULL AS cloudDienstverleningsmodel
                  , CASE
                              WHEN clean_trim_whitespace (koppeling_additionial_information) <> '' THEN clean_trim_whitespace (standaardiseer_opsommingstekens (koppeling_additionial_information))
                              ELSE NULL
                    END AS interneAantekening
                  , NULL AS gebruiktVoorReferentiecomponenten
                    --
                    -- ### todo samenwerkingGebruik, deelnemerGebruik of gemeenteGebruik

                  , CASE
                              WHEN koppeling_samenwerking_id <> ''
                                    AND koppeling_organisation_id <> '' THEN koppeling_organisation_id
                                        ELSE NULL
                    END AS deelnemers
                  , NULL AS contactpersoon
                  , CASE
                              WHEN koppeling_organisation_id = '' THEN koppeling_samenwerking_id
                              WHEN INSTR(koppeling_organisation_id, ',') = 0 THEN koppeling_organisation_id
                              ELSE ''
                    END AS afnemer
                  , CASE
                              WHEN koppeling_samenwerking_id <> '' THEN koppeling_samenwerking_id
                              ELSE koppeling_organisation_id
                    END AS `@self.organisation`
               FROM mv_koppelingen
          )
   SELECT *
     FROM moduleGebruik
    UNION
   SELECT *
     FROM moduleversieGebruik
    UNION
   SELECT *
     FROM koppelingGebruik