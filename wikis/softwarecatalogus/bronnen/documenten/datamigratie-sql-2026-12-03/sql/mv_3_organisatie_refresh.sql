-- MATERIALIZED VIEW: mv_organisaties
--
-- Organizations query using node tables with latest version selection
-- Combines municipalities, suppliers, and collaborations using consistent node table pattern
-- SQL Error [1062] [23000]: (conn=1267) Duplicate entry '0397bb5f-903c-519d-a706-713c63be9a92' for key 'PRIMARY'
-- [verwijderd: persoonsgegevens]
--
     DROP TABLE IF EXISTS mv_organisaties;

   CREATE TABLE mv_organisaties AS (
               WITH latest_municipality AS (
                       SELECT `uuid`
                            , MAX(CHANGED) AS max_changed
                         FROM node_municipality
                     GROUP BY `uuid`
                    )
                  , deelnemers AS (
                       SELECT collaboration_id
                            , organisations_id
                         FROM csv_samenwerkingen
                    )
                  , gemeenten AS (
                    -- Municipalities (Gemeenten)
                       SELECT node.`uuid` AS id
                            , node.`uuid` AS id_org
                            , 'Gemeente' AS org_type
                            , node.title AS naam
                            , CONCAT(DATE_FORMAT(FROM_UNIXTIME(node.created), '%Y-%m-%dT%H:%i:%s'), '+00:00') AS datum_geregistreerd
                            , node.`uuid` AS geregistreerd_door
                            , 'Gemeente' AS geregistreerd_door_type
                            , node.nid
                            , NULL AS samenwerkingtype
                            , node.field_url AS website
                            , node.field_contact_email
                            , node.field_contact_tel
                            , node.field_contact
                            , node.field_cbs_code
                            , deelnemers.organisations_id AS deelnemers
                         FROM node_municipality node
                         JOIN latest_municipality latest ON node.`uuid` = latest.`uuid`
                          AND node.changed = latest.max_changed
                    LEFT JOIN deelnemers ON node.`uuid` = deelnemers.collaboration_id
                        WHERE node.deleted = 0
                    )
                  , latest_collaboration AS (
                       SELECT `uuid`
                            , MAX(CHANGED) AS max_changed
                         FROM node_collaboration
                     GROUP BY `uuid`
                    )
                  , latest_collab_type AS (
                       SELECT `uuid`
                            , MAX(CHANGED) AS max_changed
                         FROM taxonomy_term_collaboration_type
                     GROUP BY `uuid`
                    )
                  , collab_type AS (
                       SELECT collab_term.*
                         FROM taxonomy_term_collaboration_type collab_term
                         JOIN latest_collab_type collab_type ON collab_term.`uuid` = collab_type.`uuid`
                          AND collab_term.changed = collab_type.max_changed
                    )
                  , samenwerkingen AS (
                    -- Collaborations (Samenwerkingen)
                       SELECT node.`uuid` AS id
                            , node.`uuid` AS id_org
                            , 'Samenwerking' AS org_type
                            , node.title AS naam
                            , CONCAT(DATE_FORMAT(FROM_UNIXTIME(node.created), '%Y-%m-%dT%H:%i:%s'), '+00:00') AS datum_geregistreerd
                            , node.`uuid` AS geregistreerd_door
                            , 'Samenwerking' AS geregistreerd_door_type
                            , node.nid
                            , sam_type.name AS samenwerkingtype
                            , node.field_url AS website
                            , node.field_contact_email
                            , node.field_contact_tel
                            , node.field_contact
                            , NULL AS field_cbs_code
                            , deelnemers.organisations_id AS deelnemers
                         FROM node_collaboration node
                         JOIN latest_collaboration latest ON node.`uuid` = latest.`uuid`
                          AND node.changed = latest.max_changed
                    LEFT JOIN collab_type sam_type ON node.field_collaboration_type = sam_type.`uuid`
                    LEFT JOIN deelnemers ON node.`uuid` = deelnemers.collaboration_id
                        WHERE node.deleted = 0
                          AND node.field_collaboration_type != ''
                    )
                  , account_leveranciers AS (
                    -- Leveranciers met een account in de SWC
                    -- ### controleer of leveranciernaam nog hetzelfde is gebleven na bewerken van mv_pakketten_bron
                    --
                       SELECT stable_uuid (node.title) AS id
                            , node.`uuid` AS id_org
                            , 'Leverancier' AS org_type
                            , node.title AS naam
                            , CONCAT(DATE_FORMAT(FROM_UNIXTIME(node.created), '%Y-%m-%dT%H:%i:%s'), '+00:00') AS datum_geregistreerd
                            , stable_uuid (node.title) AS geregistreerd_door
                            , 'Leverancier' AS geregistreerd_door_type
                            , node.nid
                            , NULL AS samenwerkingtype
                            , node.field_url AS website
                            , node.field_contact_email
                            , node.field_contact_tel
                            , node.field_contact
                            , NULL AS field_cbs_code
                            , NULL AS deelnemers
                         FROM node_supplier node
                         JOIN (
                                 SELECT `uuid`
                                      , MAX(CHANGED) AS max_changed
                                   FROM node_supplier
                               GROUP BY `uuid`
                              ) latest ON node.`uuid` = latest.`uuid`
                          AND node.changed = latest.max_changed
                        WHERE node.deleted = 0
                    )
                  , externe_leveranciers AS (
                    -- Leveranciers geregistreerd door gemeenten
                       SELECT *
                         FROM (
                                 SELECT DISTINCT leverancier_id AS id
                                      , leverancier_id_org AS id_org
                                      , 'Leverancier' AS org_type
                                      , leverancier_voorkeurnaam AS naam
                                      , datum_pakket_geregistreerd AS datum_geregistreerd
                                      , g.afnemer AS geregistreerd_door
                                      , g.gebruik_geregistreerd_door_type AS geregistreerd_door_type
                                      , ROW_NUMBER() OVER (
                                        -- selecteer row met meest recente registratie per leverancier
                                        PARTITION BY leverancier_id
                                         ORDER BY datum_pakket_geregistreerd DESC
                                        ) AS laatste_registratie
                                   FROM mv_pakketten
                              LEFT JOIN mv_gebruik g ON leverancier_id_org = g.portfolio_pakket_id
                                  WHERE 1 = 1
                                    AND aanbod_geregistreerd_door = 'extern pakket'
                              ) AS sub_externe_leveranciers
                        WHERE laatste_registratie = 1
                    )
                  , alle_leveranciers AS (
                    -- Alle Leveranciers samengevoegd en ontdubbeld door UNION ALL
                       SELECT DISTINCT id
                            , id_org
                            , org_type
                            , naam
                            , datum_geregistreerd
                            , geregistreerd_door
                            , geregistreerd_door_type
                         FROM account_leveranciers
                    UNION ALL
                       SELECT DISTINCT id
                            , id_org
                            , org_type
                            , naam
                            , datum_geregistreerd
                            , geregistreerd_door
                            , geregistreerd_door_type
                         FROM externe_leveranciers
                    )
                  , leveranciers AS (
                    -- Alle Leveranciers aangevuld met contactgegevens
                       SELECT DISTINCT al.id
                            , al.id_org
                            , al.org_type
                            , al.naam
                            , al.datum_geregistreerd
                            , al.geregistreerd_door
                            , al.geregistreerd_door_type
                            , l.nid
                            , l.samenwerkingtype
                            , l.website
                            , l.field_contact_email
                            , l.field_contact_tel
                            , l.field_contact
                            , l.field_cbs_code
                            , l.deelnemers
                         FROM alle_leveranciers al
                    LEFT JOIN account_leveranciers l USING (id)
                    )
                  , organisaties AS (
                       SELECT *
                         FROM gemeenten
                        UNION
                       SELECT *
                         FROM leveranciers
                        UNION
                       SELECT *
                         FROM samenwerkingen
                    )
             SELECT id
                  , org_type AS `type`
                  , id_org
                  , naam
                  , datum_geregistreerd
                  , geregistreerd_door
                  , geregistreerd_door_type
                  , nid
                  , samenwerkingtype
                  , website
                  , field_contact_email AS '_e-mailadres'
                  , genereer_test_email (field_contact_email, LEFT (splits_naam (field_contact_email, 'voornaam'), 3)) AS `e-mailadres`
                  , field_contact_tel AS _telefoonnummer_org
                  , normaliseer_telefoon (field_contact_tel, 'vast') AS _telefoonnummer
                  , CASE
                              WHEN field_contact_tel IS NOT NULL THEN '+31 23 4567890'
                    END AS telefoonnummer
                  , field_contact AS contactpersoon
                  , field_cbs_code AS cbsCode
                  , deelnemers
                  , 'Actief' AS `status`
                  , 'Gemeenten' AS sector
               FROM organisaties
           ORDER BY `type`
                  , naam
          );

   CREATE INDEX idx_id_org ON mv_organisaties (id (36));