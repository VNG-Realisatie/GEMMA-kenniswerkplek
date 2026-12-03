--
--  moduleversie
--
     WITH enriched_records AS (
          -- Bepaal geregistreerd_door en organisatie
             SELECT pakket.pakketversie_id AS id
                  , pakket.pakket_id AS module
                  , pakket.pakketversie_voorkeurnaam AS versie
                  , pakket.pakketversie_beschrijving
                  , splits_beschrijving (pakket.pakketversie_beschrijving, 'kort') AS beschrijvingKort
                  , splits_beschrijving (pakket.pakketversie_beschrijving, 'lang') AS beschrijvingLang
                  , pakket.mutatiedatum_pakketversie AS _datumLaatsteWijziging
                  , pakket.pakketversie_status AS `status`
                  , pakket.start_ontwikkeling AS datumInOntwikkeling
                  , pakket.start_test AS _datumInTest
                  , pakket.start_distributie AS datumInGebruik
                  , pakket.start_einde_ondersteuning AS datumEindeOndersteuning
                  , CASE
                              WHEN pakket.aanbod_geregistreerd_door = 'extern pakket' THEN mv_gebruik.gebruik_geregistreerd_door_type
                              WHEN pakket.aanbod_geregistreerd_door = 'leverancier' THEN 'Leverancier'
                              ELSE 'Onbekend'
                    END AS geregistreerd_door
                  , CASE
                              WHEN pakket.aanbod_geregistreerd_door = 'extern pakket' THEN mv_gebruik.gebruik_geregistreerd_door
                              WHEN pakket.aanbod_geregistreerd_door = 'leverancier' THEN pakket.leverancier_id
                              ELSE 'Onbekend'
                    END AS '@self.organisation'
                  , datum_pakketversie_geregistreerd AS `@self.created`
               FROM mv_pakketten pakket
          LEFT JOIN mv_gebruik ON pakket.pakketversie_id_org = mv_gebruik.portfolio_pakketversie_id
              WHERE 1 = 1
          )
        , ranked_records AS (
          -- Prioriteer: Leverancier > Samenwerking > Gemeente, dan meest recente datum
             SELECT *
                  , ROW_NUMBER() OVER (
                    PARTITION BY id
                     ORDER BY CASE geregistreerd_door
                                        WHEN 'Leverancier' THEN 1
                                        WHEN 'Samenwerking' THEN 2
                                        WHEN 'Gemeente' THEN 3
                                        ELSE 4
                              END
                            , `@self.created` DESC
                    ) AS rn
               FROM enriched_records
          )
          -- Selecteer één unieke rij per id
   SELECT id
        , module
        , versie
        , pakketversie_beschrijving
        , beschrijvingKort
        , beschrijvingLang
        , _datumLaatsteWijziging
        , `status`
        , datumInOntwikkeling
        , _datumInTest
        , datumInGebruik
        , datumEindeOndersteuning
        , geregistreerd_door
        , `@self.created`
        , `@self.organisation`
     FROM ranked_records
    WHERE rn = 1
 ORDER BY module
        , `@self.created`;