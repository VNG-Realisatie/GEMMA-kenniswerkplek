-- Selecteer organisaties.csv-bestand

-- Verwijder dubbele organisaties die zijn geregistreerd door gemeenten
-- behoud de door leverancier geregistreerde

   SELECT o.id
        , o.type
        , o.`type` AS organisatieType
        , o.samenwerkingtype
        , o.naam
        , normaliseer_url (o.website) AS website
        , o.`e-mailadres`
        , o.telefoonnummer
        , o.cbsCode
        , o.deelnemers
        , o.`status`
        , o.sector
        , o.geregistreerd_door_type AS geregistreerd_door
        , o.geregistreerd_door AS `@self.organisation`
        , o.datum_geregistreerd AS `@self.created`
     FROM mv_organisaties o
LEFT JOIN (
             SELECT d.id
               FROM mv_organisaties d
           GROUP BY d.id
             HAVING COUNT(*) > 1
          ) duplicates ON duplicates.id = o.id
    WHERE duplicates.id IS NULL
       OR o.geregistreerd_door_type = 'Leverancier'
 ORDER BY o.`type`
        , o.naam;