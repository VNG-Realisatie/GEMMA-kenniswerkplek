--  Module
   SELECT DISTINCT pakket_id AS id
        , leverancier_id AS aanbieder
        , pakket_voorkeurnaam AS naam
        , pakket_naam AS _pakket_naam
          --  , pakketversie_naam

        , splits_beschrijving (pakket_beschrijving, 'kort') AS beschrijvingKort
        , splits_beschrijving (pakket_beschrijving, 'lang') AS beschrijvingLang
        , normaliseer_url (pakket_url_productpagina) AS website
        , cloudDienstverleningsmodelGEMMA (pakketversie_ondersteunde_technologien) AS cloudDienstverleningsmodelGEMMA
        , cloudDienstverleningsmodel (pakketversie_ondersteunde_technologien) AS cloudDienstverleningsmodel
        , mutatiedatum_pakket AS _datumLaatsteWijziging
          --  , referentiecomponenten_leverancier AS referentiecomponent_TEMP

        , referentiecomponent_id_leverancier AS referentieComponenten
          -- , NULL AS technologiecomponenten
          -- , NULL AS beheertBedrijfsobjecten
          -- , NULL AS raadpleegtBedrijfsobjecten

        , CASE
                    WHEN LOWER(leverancier_voorkeurnaam) LIKE '%open source%' THEN 'Open source'
                    WHEN LOWER(pakket_voorkeurnaam) LIKE '%open source%' THEN 'Open source'
                    WHEN LOWER(pakketversie_voorkeurnaam) LIKE '%open source%' THEN 'Open source'
                    ELSE 'Closed source'
          END AS licentietype
        , NULL AS licentie
          --
          --  enum met "Applicatie", "Systeemsoftware"

        , `type`
        , `type` AS moduleType
          --
          --  , leverancier_id AS eigenaar

        , CASE
                    WHEN aanbod_geregistreerd_door = 'extern pakket' THEN mv_gebruik.gebruik_geregistreerd_door_type
                    WHEN aanbod_geregistreerd_door = 'leverancier' THEN 'Leverancier'
                    ELSE 'Onbekend'
          END AS geregistreerd_door
        , CASE
                    WHEN aanbod_geregistreerd_door = 'extern pakket' THEN mv_gebruik.gebruik_geregistreerd_door
                    WHEN aanbod_geregistreerd_door = 'leverancier' THEN leverancier_id
                    ELSE 'Onbekend'
          END AS '@self.organisation'
        , datum_pakket_geregistreerd AS `@self.created`
     FROM mv_pakketten
LEFT JOIN mv_gebruik ON mv_pakketten.pakket_id_org = mv_gebruik.portfolio_pakket_id
    WHERE 1 = 1
      AND laatste_pakketversie = 1
          -- AND aanbod_geregistreerd_door = 'leverancier'
 GROUP BY pakket_id
 ORDER BY pakket_id;