--  =============================================================================
--  MATERIALIZED VIEW: mv_pakketten
--  draai na importeren van refined en bewerkt csv in mv_pakketten_bewerkt
--
--  creeert tabel mv_pakketten en indexen voor mv_pakketten
--    selecteert alle bewerkte regels uit mv_pakketten_bewerkt en genereert nieuwe id's
--  =============================================================================
     DROP TABLE IF EXISTS mv_pakketten;

   CREATE TABLE mv_pakketten AS (
               WITH pakket_stable_ids AS (
                       SELECT pakketversie_id_org
                            , pakket_id_org
                            , stable_uuid (leverancier_voorkeurnaam) AS leverancier_id
                            , stable_uuid (CONCAT(leverancier_voorkeurnaam, pakket_voorkeurnaam)) AS pakket_id
                            , stable_uuid (CONCAT(leverancier_voorkeurnaam, pakket_voorkeurnaam, pakketversie_voorkeurnaam)) AS pakketversie_id
                         FROM mv_pakketten_bewerkt
                    )
             SELECT leverancier_naam
                  , pakket_naam
                  , pakketversie_naam
                  , leverancier_voorkeurnaam
                  , pakket_voorkeurnaam
                  , pakketversie_voorkeurnaam
                    --
                    -- pakketversies gesorteerd op mutatiedatum en voorkeurnaam
                    --  met prioriteit voor pakketten geregistreerd door leverancier
                    -- selecteer laatste_pakketversie=1

                  , ROW_NUMBER() OVER (
                    PARTITION BY pakket_id
                     ORDER BY CASE
                                        WHEN aanbod_geregistreerd_door = 'leverancier' THEN 1
                                        ELSE 2
                              END ASC
                            , mutatiedatum_pakketversie DESC
                            , pakketversie_voorkeurnaam DESC
                    ) AS laatste_pakketversie
                  , mutatiedatum_pakket
                  , mutatiedatum_pakketversie
                  , aanbod_geregistreerd_door
                  , pakket_url_productpagina
                  , pakket_beschrijving
                  , pakketversie_beschrijving
                  , pakketversie_status
                  , start_ontwikkeling
                  , start_test
                  , start_distributie
                  , start_einde_ondersteuning
                  , referentiecomponenten_leverancier
                  , referentiecomponent_id_leverancier
                  , ondersteuning_standaardversies
                  , pakketversie_ondersteunde_technologien
                  , `type`
                  , datum_pakket_geregistreerd
                  , datum_pakketversie_geregistreerd
                  , pakket.leverancier_id_org
                  , pakket.pakket_id_org
                  , pakket.pakketversie_id_org
                  , ids.leverancier_id
                  , ids.pakket_id
                  , ids.pakketversie_id
               FROM mv_pakketten_bewerkt AS pakket
               JOIN pakket_stable_ids AS ids USING (pakketversie_id_org, pakket_id_org)
           ORDER BY leverancier_voorkeurnaam
                  , pakket_voorkeurnaam
                  , laatste_pakketversie ASC
          );

   CREATE INDEX idx_leverancier_id_org ON mv_pakketten (leverancier_id_org (36));

   CREATE INDEX idx_pakket_id_org ON mv_pakketten (pakket_id_org (36));

   CREATE INDEX idx_pakketversie_id_org ON mv_pakketten (pakketversie_id_org (36));