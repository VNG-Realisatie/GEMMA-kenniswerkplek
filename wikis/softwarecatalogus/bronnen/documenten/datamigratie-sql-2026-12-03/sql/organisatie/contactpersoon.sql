-- Contactpersonen
-- Join User tabel met organisatie tabellen (node-<org> tabellen)
--      Voor samenwerkingen gelinkt op node-id (nid) ipv de uuid (uitzondering in user tabel)
--      Contactpersoon aangevuld met contactgegevens van gemeenten, leveranciers en samenwerkingen
-- Namen opgesplitst in voornaam, achternaam en tussenvoegsel
-- Voor test:
--       E-mailadressen geanonimiseerd
--       Achternamen vervangen door 'een achternaam'
--       Telefoonnummers vervangen door een standaard nummer
--
     WITH latest_users AS (
             SELECT users.*
               FROM user_user users
               JOIN (
                       SELECT uid
                            , MAX(last_access) AS max_last_access
                         FROM user_user
                     GROUP BY uid
                    ) latest ON users.uid = latest.uid
                AND users.last_access = latest.max_last_access
              WHERE users.deleted = 0
                AND users.last_access <> ''
                AND users.last_access > 1656580389 -- 3 jaar geleden ingelogd
                AND users.uid > 1 -- skip anoniem en admin
                AND (
                    users.field_gemeente <> ''
                 OR users.field_leverancier <> ''
                 OR users.field_collaborations <> ''
                    )
          )
        , users_organisation AS (
             SELECT users.*
                  , organisaties.id AS org_id
                  , organisaties.naam AS org_naam
                  , organisaties.contactpersoon
                  , organisaties.`_e-mailadres`
                  , organisaties.`e-mailadres`
                  , organisaties.telefoonnummer
                  , organisaties._telefoonnummer
                  , organisaties.type AS _organisatie_type
                  , organisaties.geregistreerd_door_type AS _organisatie_geregistreerd_door_type
                  , CASE
                              WHEN LOWER(users.name) = LOWER(organisaties.`_e-mailadres`) THEN organisaties.contactpersoon
                              ELSE users.name
                    END AS naam
               FROM latest_users users
          LEFT JOIN mv_organisaties organisaties ON (
                    (
                    organisaties.`type` = 'Gemeente'
                AND users.field_gemeente = organisaties.id
                AND users.field_gemeente <> ''
                    )
                 OR (
                    organisaties.`type` = 'Leverancier'
                    -- ### joinen met te maken view_organization
                AND users.field_leverancier = organisaties.id_org
                AND users.field_leverancier <> ''
                    )
                 OR (
                    organisaties.`type` = 'Samenwerking'
                    -- #### moet contactpersoon niet gewoon aan uuid van samenwerking hangen?
                AND FIND_IN_SET(organisaties.nid, users.field_collaborations) > 0
                AND users.field_collaborations <> ''
                    )
                    )
          )
          --  user kan lid zijn van meerder organisaties, user id moet uniek zijn
   SELECT stable_uuid (CONCAT(uid, org_id)) AS id
        , org_id AS organisatie
        , org_naam AS _organisatie_naam
        , splits_naam (naam, 'voornaam') AS _voornaam
        , LEFT (splits_naam (naam, 'voornaam'), 3) AS voornaam
        , splits_naam (naam, 'tussenvoegsel') AS _tussenvoegsel
        , NULL AS tussenvoegsel
        , splits_naam (naam, 'achternaam') AS _achternaam
        , 'met een achternaam' AS achternaam
        , mail AS `_e-mailadres`
        , genereer_test_email (mail, LEFT (splits_naam (mail, 'voornaam'), 3)) AS `e-mailadres`
        , _telefoonnummer
        , telefoonnummer
        , roles AS _roles_TEMP
        , formatteer_rollen (roles) AS rollen
        , field_notification_subscribe AS notificaties
        , _organisatie_type
        , _organisatie_geregistreerd_door_type
        , org_id AS `@self.organisation`
        , CASE
          -- Aanspreekpunten: als contactpersoon hetzelfde e-mailadres gebruikt als de organisatie
                    WHEN LOWER(mail) = LOWER(`_e-mailadres`) THEN '2025-01-01T00:00:00+00:00'
                    ELSE ''
          END AS `@self.created`
     FROM users_organisation
    WHERE uid <> ''
      AND org_id <> ''
 ORDER BY _organisatie_naam
        , naam;