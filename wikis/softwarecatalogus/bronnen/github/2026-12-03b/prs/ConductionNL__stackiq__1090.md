# ConductionNL/stackiq#1090 chore(parity): wave 5, GLPI source read and driven at 11.0.9, four docs columns re-read, 42 demand rows

- URL: https://github.com/ConductionNL/stackiq/pull/1090
- Status: merged; gemerged: ja op 2026-09-26T21:57:02Z door rubenvdlinde
- Auteur: rubenvdlinde; aangemaakt: 2026-09-26T21:56:54Z
- Branches: parity/wave5-competitor-source-read → development

## Beschrijving

Wave 5 for stackiq's parity matrix. It deepens all five competitor columns, records where each competitor publishes its capabilities, and adds 42 demand rows mined from tenders, feature requests, roadmaps and changelogs. The diff is `openspec/parity/capabilities.json` only. No page, test or code changed, so the product's suites are unaffected and were not run.

Read against `development` at b8e7db0c0fb2f119cfbfc14348fb49cf1f7c96d5, which matched `git ls-remote` when the clone was built.

## How each competitor was read
- **GLPI**: source read at tag 11.0.9 (commit 2a44dd15; `version/11.0.9` and `src/autoload/constants.php:43` agree) on every row. Plugins read at their own tags where a row depends on one: pluginsGLPI/datainjection 2.15.11, pluginsGLPI/fields 1.24.5, yild/gdprropa 1.0.3 (declares GLPI 10 only). I then drove a lab at 11.0.9 for 26 rows, each marked "Driven on the lab at 11.0.9". Grade `driven`. The drive confirmed every source rating and moved none.
- **VNG GEMMA Softwarecatalogus**: public documentation of the live softwarecatalogus.nl only (the Drupal 7 build in production). The successor build on github.com/VNG-Realisatie is our own work, so nothing from that repo counts as incumbent evidence. Its PvE wensen appear only as the origin of demand rows, and six VNG cells that would have rested on a wens are `unknown`.
- **TOPdesk**: public docs read through the docs.topdesk.com offline search index, with every cited URL re-fetched at HTTP 200, plus the tip.topdesk.com roadmap data. releasenotes.topdesk.com (a JavaScript app) and community.topdesk.com/ideas (403) could not be read.
- **SAP LeanIX**: read through help.sap.com's public JSON endpoints, the updates.leanix.net announcements and the Productboard roadmap card data.
- **BlueDolphin**: read at help.bluedolphin.io and bluedolphin.io product news. ValueBlue rebranded in April 2026, and the old support domains are dead or behind a challenge. GEMMA and BIO rows stay unknown, except arch-ggm-link, which is partial on a third-party Gemeente Delft README and names it.

Closed systems: public documents only, no trial accounts. A `no` appears only where a page states the absence or an open request says it is missing.

## Verifier before
```
parity-verify: openspec/parity/capabilities.json
  134 rated rows, 39 pending, 6 systems

system-without-sources  (5)
    system 'vng-softwarecatalogus' has no sources object, so nobody can tell which of its docs, roadmap, changelog and tenders were looked for
    system 'sap-leanix' has no sources object, so nobody can tell which of its docs, roadmap, changelog and tenders were looked for
    system 'bluedolphin' has no sources object, so nobody can tell which of its docs, roadmap, changelog and tenders were looked for
    system 'glpi' has no sources object, so nobody can tell which of its docs, roadmap, changelog and tenders were looked for
    system 'topdesk' has no sources object, so nobody can tell which of its docs, roadmap, changelog and tenders were looked for

unknown-cells  (1)
    710 cells rate unknown. That is legitimate, and it is listed so it cannot hide: capabilities[land-application-modules] vng-softwarecatalogus, capabilities[land-application-modules] bluedolphin, capabilities[land-application-modules] glpi, capabilities[land-application-modules] topdesk, capabilities[land-module-versions] vng-softwarecatalogus, capabilities[land-module-versions] sap-leanix, capa ...

6 finding(s) in 2 check(s)
report-only: pass --strict to fail on these
```
strict profile before:
```
parity-verify: openspec/parity/capabilities.json
  134 rated rows, 39 pending, 6 systems

unknown-cells  (1)
    710 cells rate unknown. That is legitimate, and it is listed so it cannot hide: capabilities[land-application-modules] vng-softwarecatalogus, capabilities[land-application-modules] bluedolphin, capabilities[land-application-modules] glpi, capabilities[land-application-modules] topdesk, capabilities[land-module-versions] vng-softwarecatalogus, capabilities[land-module-versions] sap-leanix, capa ...

1 finding(s) in 1 check(s)
```

## Verifier after
```
parity-verify: openspec/parity/capabilities.json
  175 rated rows, 40 pending, 6 systems

unknown-cells  (1)
    470 cells rate unknown. That is legitimate, and it is listed so it cannot hide: capabilities[land-application-modules] vng-softwarecatalogus, capabilities[land-application-modules] topdesk, capabilities[land-module-versions] bluedolphin, capabilities[land-module-versions] topdesk, capabilities[land-suite] vng-softwarecatalogus, capabilities[land-suite] topdesk, capabilities[land-sectors] topde ...

1 finding(s) in 1 check(s)
report-only: pass --strict to fail on these
```
strict profile after (exit 0):
```
parity-verify: openspec/parity/capabilities.json
  175 rated rows, 40 pending, 6 systems

unknown-cells  (1)
    470 cells rate unknown. That is legitimate, and it is listed so it cannot hide: capabilities[land-application-modules] vng-softwarecatalogus, capabilities[land-application-modules] topdesk, capabilities[land-module-versions] bluedolphin, capabilities[land-module-versions] topdesk, capabilities[land-suite] vng-softwarecatalogus, capabilities[land-suite] topdesk, capabilities[land-sectors] topde ...

1 finding(s) in 1 check(s)
```

## Grade per system

| system | grade before | readOn before | grade after | readOn after | how it was read |
|---|---|---|---|---|---|
| vng-softwarecatalogus | docs-only | 2026-07-23 | docs-only | 2026-09-26 | Public documentation of the live softwarecatalogus.nl (the Drupal 7 build in production) read 2026-09-26. The successor build on github.com/VNG-Realisatie is Conduction's own work (stackiq), so nothing from that repository counts as evidence for this column; its PvE wensen are used only as the origin of demand rows. |
| sap-leanix | docs-only | 2026-07-23 | docs-only | 2026-09-26 | Public SAP LeanIX documentation read 2026-09-26 through help.sap.com public JSON endpoints, the updates.leanix.net announcements and the Productboard roadmap card data at roadmap.leanix.net. No trial, no login. |
| bluedolphin | docs-only | 2026-07-23 | docs-only | 2026-09-26 | Public BlueDolphin documentation read 2026-09-26 at help.bluedolphin.io and bluedolphin.io product news (ValueBlue rebranded to BlueDolphin in April 2026; the old support domains are dead or behind a challenge). No trial, no login. |
| glpi | docs-only | 2026-07-23 | driven | 2026-09-26 | Source read at tag 11.0.9 across all 173 rows (routes, itemtypes, schema, rights, templates, locales, tests), plugins pluginsGLPI/datainjection 2.15.11, pluginsGLPI/fields 1.24.5 and yild/gdprropa 1.0.3 read at their tags where a row depends on them. Then driven on a lab at 11.0.9 (glpi/glpi:11.0.9, market-intelligence stackiq/glpi) for 26 rows marked "Driven on the lab at 11.0.9"; the rest rest on the source read at the same version. |
| topdesk | docs-only | 2026-07-23 | docs-only | 2026-09-26 | Public TOPdesk documentation read 2026-09-26 through the docs.topdesk.com offline search index, with every cited URL re-fetched at HTTP 200; the public roadmap on tip.topdesk.com read from its embedded data. No trial, no login. |

## Ratings per column (yes/partial/no/unknown)

| column | before, 173 rows | after, same 173 rows | after, all 215 rows | cells changed on the 173 | of which were rated before |
|---|---|---|---|---|---|
| stackiq | 39/80/54/0 | 39/80/54/0 | 41/86/87/1 | 0 | 0 |
| vng-softwarecatalogus | 22/7/7/137 | 37/34/2/100 | 38/41/2/134 | 52 | 10 |
| sap-leanix | 22/11/2/138 | 71/34/5/63 | 82/41/6/86 | 85 | 10 |
| bluedolphin | 14/5/1/153 | 41/39/2/91 | 50/44/2/119 | 67 | 4 |
| glpi | 37/6/1/129 | 56/40/77/0 | 64/47/104/0 | 133 | 4 |
| topdesk | 16/4/0/153 | 36/29/3/105 | 38/38/9/130 | 50 | 2 |

VNG cells that dropped from `no` to `unknown`, because they rested on a research gap claim: sec-vulnerability-register, life-eol-warning, ctr-register and ctr-expiry-alert (four, not five). Two more VNG cells moved off `no` on live-site evidence: life-phase to yes and life-roadmap to partial.

## Demand rows added (42)

| id | section | origin | originUrl | stackiq | vng-softwarecatalogus | sap-leanix | bluedolphin | glpi | topdesk |
|---|---|---|---|---|---|---|---|---|---|
| arch-ggm-link | capabilities | tender | https://www.tenderned.nl/aankondigingen/overzicht/398728 | no | unknown | unknown | partial | no | unknown |
| arch-views-office | capabilities | tender | https://www.tenderned.nl/aankondigingen/overzicht/398728 | no | partial | partial | partial | no | unknown |
| arch-data-model | capabilities | tender | https://www.tenderned.nl/aankondigingen/overzicht/398728 | no | unknown | partial | yes | no | unknown |
| org-access-review | capabilities | tender | https://www.tenderned.nl/aankondigingen/overzicht/398728 | no | partial | unknown | partial | no | partial |
| comp-processing-register | capabilities | tender | https://www.tenderned.nl/aankondigingen/overzicht/398728 | yes | unknown | unknown | unknown | no | unknown |
| mkt-tender-product-info | capabilities | tender | https://www.tenderned.nl/aankondigingen/overzicht/418890 | partial | yes | unknown | unknown | no | unknown |
| life-value-assessment | capabilities | tender | https://www.tenderned.nl/aankondigingen/overzicht/398728 | no | unknown | yes | yes | no | unknown |
| comp-security-officer-signoff | capabilities | featureRequest | https://github.com/VNG-Realisatie/Softwarecatalogus/issues/136 | no | unknown | partial | unknown | no | unknown |
| comp-processing-register-generate | capabilities | featureRequest | https://github.com/VNG-Realisatie/Softwarecatalogus/issues/82 | no | unknown | unknown | unknown | no | unknown |
| ctr-collective-agreements | capabilities | featureRequest | https://github.com/VNG-Realisatie/Softwarecatalogus/issues/50 | no | partial | unknown | unknown | no | unknown |
| share-compliance-documents | capabilities | featureRequest | https://github.com/VNG-Realisatie/Softwarecatalogus/issues/41 | partial | unknown | unknown | unknown | no | unknown |
| sec-baseline-classification | capabilities | featureRequest | https://github.com/VNG-Realisatie/Softwarecatalogus/issues/46 | partial | unknown | unknown | unknown | no | unknown |
| mkt-side-by-side-compare | capabilities | featureRequest | https://github.com/VNG-Realisatie/Softwarecatalogus/issues/31 | no | unknown | unknown | unknown | partial | unknown |
| org-act-as-user | capabilities | featureRequest | https://github.com/VNG-Realisatie/Softwarecatalogus/issues/104 | no | unknown | unknown | unknown | yes | unknown |
| comp-common-ground-fit | capabilities | featureRequest | https://github.com/VNG-Realisatie/Softwarecatalogus/issues/147 | no | partial | unknown | unknown | no | unknown |
| land-version-carry-connections | capabilities | featureRequest | https://www.softwarecatalogus.nl/gebruikersonderzoek%202021 | no | partial | partial | unknown | no | unknown |
| comp-retention-cleanup | capabilities | changelog | https://tip.topdesk.com/c/152-more-control-over-card-file-removal | no | unknown | partial | unknown | partial | yes |
| land-dependent-fields | capabilities | roadmap | https://tip.topdesk.com/c/87-field-dependencies-brand-type-model- | no | unknown | unknown | unknown | partial | no |
| land-change-entry-type | capabilities | roadmap | https://tip.topdesk.com/c/89-changing-the-type-of-an-asset | no | unknown | unknown | unknown | partial | no |
| ins-ai-action-audit | capabilities | roadmap | https://tip.topdesk.com/c/252-audit-logging-for-topdesk-mcp-server | no | unknown | unknown | unknown | no | no |
| sec-multi-factor-sign-in | capabilities | roadmap | https://tip.topdesk.com/c/162-support-multi-factor-authentication-mfa- | no | unknown | unknown | unknown | yes | partial |
| sec-password-policy | capabilities | roadmap | https://tip.topdesk.com/c/163-enforce-strong-passwords | no | unknown | yes | unknown | yes | no |
| ops-change-risk-score | capabilities | roadmap | https://tip.topdesk.com/c/241-ai-risk-prediction- | no | unknown | unknown | unknown | no | no |
| conn-auto-populate-dependencies | capabilities | featureRequest | https://github.com/glpi-project/roadmap/discussions/336 | no | unknown | yes | yes | no | unknown |
| ctr-linked-contracts | capabilities | featureRequest | https://github.com/glpi-project/roadmap/discussions/182 | no | unknown | unknown | unknown | no | partial |
| ctr-contract-owner | capabilities | featureRequest | https://github.com/glpi-project/roadmap/discussions/290 | partial | unknown | yes | unknown | no | yes |
| life-dates-follow-status | capabilities | featureRequest | https://github.com/glpi-project/roadmap/discussions/457 | no | unknown | unknown | unknown | partial | unknown |
| org-assigned-only-rights | capabilities | changelog | https://github.com/glpi-project/glpi/releases/tag/11.0.0 | no | unknown | partial | unknown | yes | partial |
| ops-own-house-style | capabilities | changelog | https://github.com/glpi-project/glpi/releases/tag/11.0.0 | yes | unknown | yes | unknown | yes | partial |
| land-copy-entry | capabilities | changelog | https://github.com/glpi-project/glpi/releases/tag/11.0.0 | partial | partial | yes | partial | yes | partial |
| land-ai-agent-inventory | capabilities | changelog | https://updates.leanix.net/announcements/discover-verify-and-govern-ai-assets-with-sap-ai-agent-hub | no | unknown | yes | unknown | partial | unknown |
| arch-decision-register | capabilities | changelog | https://updates.leanix.net/announcements/classify-architecture-decisions-with-dropdown-fields | no | unknown | yes | unknown | no | unknown |
| ins-natural-language-query | capabilities | changelog | https://updates.leanix.net/announcements/answer-your-questions-in-seconds-with-the-enterprise-architecture-assistant | no | unknown | yes | yes | no | partial |
| comp-ai-act-classification | capabilities | roadmap | https://roadmap.leanix.net/c/812-meta-model-eu-ai-act-extension | no | unknown | partial | unknown | no | unknown |
| life-version-tolerance | capabilities | roadmap | https://roadmap.leanix.net/c/830-ea-assistant-technology-successor-planning | no | unknown | no | unknown | no | unknown |
| arch-diagram-version-compare | capabilities | changelog | https://updates.leanix.net/announcements/compare-the-content-of-different-diagram-versions | no | unknown | yes | unknown | no | unknown |
| share-lifecycle-conditional-sync | capabilities | changelog | https://bluedolphin.io/blog/november-2025-product-updates-effortless-enterprise-architecture-management/ | unknown | unknown | unknown | yes | yes | partial |
| ins-usage-analytics | capabilities | changelog | https://bluedolphin.io/blog/february-2026-bluedolphin-updates-more-visibility-better-governance-smarter-insights/ | no | partial | unknown | yes | no | partial |
| land-move-between-workspaces | capabilities | changelog | https://bluedolphin.io/blog/june-2026-bluedolphin-updates/ | no | unknown | unknown | yes | yes | unknown |
| arch-process-step-fields | capabilities | changelog | https://bluedolphin.io/blog/july-2026-bluedolphin-updates/ | no | unknown | unknown | yes | no | unknown |
| arch-view-tags | capabilities | changelog | https://help.bluedolphin.io/en/articles/16096602-discover-and-manage-views-in-the-views-list | no | unknown | unknown | yes | no | unknown |
| org-field-level-permissions | pending | roadmap | https://tip.topdesk.com/c/88-permission-for-fields-and-or-widgets | partial | unknown | yes | partial | partial | no |

How the demand rows were formed: 7 come from tenders. Helmond's Architectuur Repository (TenderNed 398728) gives REQ3/61, REQ19, REQ54, REQ78, REQ4 and REQ41. The standard municipal clause pointing suppliers to the Softwarecatalogus (TenderNed 418890 Noordwijk, 417169, 415897, 383984) gives one more. The other 35 come from reader proposals: 9 VNG, 8 TOPdesk, 8 GLPI, 6 LeanIX and 6 BlueDolphin, deduplicated. GLPI's sec-two-factor-login was merged into TOPdesk's sec-multi-factor-sign-in, and ins-natural-language-query was proposed by both LeanIX and BlueDolphin. VNG's comp-processing-register was renamed comp-processing-register-generate, because the name was taken by a tender row. org-field-level-permissions sits in `pending`, because stackiq's side rests only on property-level authorization declared in the register. stackiq's column on the new rows is read from code with the two-hop trace. Every other column was back-filled on every new row.

## Lab and images
- `glpi/glpi:11.0.9`: 1.18 GB, pulled, then removed after the drive. `mariadb:10.6` (316 MB) was already on the box and was kept.
- Compose project `lab-stackiq-glpi` on port block 19 (127.0.0.1:19880), torn down with `down -v`.
- `smoke.sh` passed on the fresh instance and again before teardown, both times with the wrong-password control.
- Lab files are in ConductionNL/market-intelligence#183.

## Where the method was harder
- The first launch died on an account session limit before any reader wrote a pack. The relaunch rule ("first pack after 6 rows, no survey first") is what made the second run leave a trail.
- GLPI's source read found capabilities that its docs pass had missed, and it also produced 77 grounded `no` cells: absence is provable from a source tree but not from a vendor's docs. That asymmetry is why the closed columns keep far more unknowns.
- The drive found configuration gates the source read could not see. Both APIs are off after install, the default profile does not make an Appliance associable to tickets, demonstration dashboards are on, and the marketplace needs a GLPI Network registration.
- Tender requirements are parsed for only one architecture-tool tender (Helmond). The VNG Softwarecatalogus renewal tenders (TenderNed 343458, 354602, 401475) have no parsed requirements in the intelligence database.
- No tender names LeanIX, and no TenderNed tender names GLPI.
- The fold rewrote 7 existing ` -- ` dashes in older notes to commas (prose rule). Nothing else in the existing rows' prose changed.

## Every rating change on a cell that was rated before

Cells that were `unknown` and are now rated are counted in the table, not listed.

- conn-list-page vng-softwarecatalogus: partial to yes. https://www.softwarecatalogus.nl/node/13683: "Alle koppelingen ... staan de koppelingen van alle gemeenten en samenwerkingsverbanden ... Door te klikken op het icoontje rechts van een koppeling, krijg je nog enige detail informatie" (read 2026-09-26). Reached on: Inlogmenu > Alle koppelingen (logged-in municipal users).
- comp-forum-standaardisatie vng-softwarecatalogus: yes to partial. https://www.softwarecatalogus.nl/inkoopondersteuning%20standaarden: "De verplichte standaarden zijn: ... de open standaarden die onder het pas-toe-of-leg-uit regime van de overheid binnen het werkingsgebied vallen" (read 2026-09-26); https://www.softwarecatalogus.nl/pakket/archi: package version shows "Verplichte standaarden ... Ondersteuning Compliancy Testrapport" (read 2026-09-26). Comply-or-ex
- life-phase vng-softwarecatalogus: no to yes. https://www.softwarecatalogus.nl/node/16564: A1: "Bij de oude versie kan de status gewijzigd worden in uit-te-faseren / uitgefaseerd" (read 2026-09-26); https://www.softwarecatalogus.nl/voortgang-verbeteren: "pakketversies hebben de status Gepland óf Uit te faseren" (read 2026-09-26); https://www.softwarecatalogus.nl/node/30355: "Vul onder Planning bij Status in gebruik in" (read 2026-09-26). Reac
- life-roadmap vng-softwarecatalogus: no to partial. https://www.softwarecatalogus.nl/node/19703: "de uit te faseren applicaties van die status worden voorzien inclusief datum. Zo ontstaat inzicht in het totale huidige- en doel-landschap in 1 overzicht" (read 2026-09-26). Dates per status, no roadmap view described. Reached on: Mijn softwarecatalogus > Pakketten > Planning.
- sec-vulnerability-register vng-softwarecatalogus: no to unknown. unknown: no vulnerability register is described; the docs do not state its absence either (the IBD-foto export only hands CPE identifiers to the IBD); searched https://www.softwarecatalogus.nl/node/16564, https://www.softwarecatalogus.nl/node/13683, https://www.softwarecatalogus.nl/node/19703, https://www.softwarecatalogus.nl/Gebruikershandleiding_leverancier, https://www.softwarecatalogus.nl/Hoe%
- ins-faceted-search vng-softwarecatalogus: partial to yes. https://www.softwarecatalogus.nl/node/13683: "Aan de linkerkant staan zogenaamde filter mogelijkheden. Deze werken ook in combinatie ... Achter de te zetten filters staat een getal" (read 2026-09-26); https://www.softwarecatalogus.nl/pakketversies: facets Leverancier, Standaard, Referentiecomponent, Status planning, Domein, Doelgroep, Bedrijfsfunctie (read 2026-09-26). Reached on: Alle pakketten /
- mkt-free-public-service vng-softwarecatalogus: yes to unknown. unknown: public browsing is open ("Iedereen kan de softwarecatalogus raadplegen", FAQ E6) but no page states the use is free of charge; searched https://www.softwarecatalogus.nl/node/16564, https://www.softwarecatalogus.nl/node/13683, https://www.softwarecatalogus.nl/node/19703, https://www.softwarecatalogus.nl/Gebruikershandleiding_leverancier, https://www.softwarecatalogus.nl/hoe-kan-ik-me-als-l
- life-eol-warning vng-softwarecatalogus: no to unknown. unknown: suppliers set a status "Einde ondersteuning" and municipalities are notified of supplier changes, but an advance warning before support ends is not described; searched https://www.softwarecatalogus.nl/node/16564, https://www.softwarecatalogus.nl/node/13683, https://www.softwarecatalogus.nl/node/19703, https://www.softwarecatalogus.nl/Gebruikershandleiding_leverancier, https://www.software
- ctr-register vng-softwarecatalogus: no to unknown. unknown: contracts are not described in the public docs; their absence is not stated either; searched https://www.softwarecatalogus.nl/node/16564, https://www.softwarecatalogus.nl/node/13683, https://www.softwarecatalogus.nl/node/19703, https://www.softwarecatalogus.nl/Gebruikershandleiding_leverancier, https://www.softwarecatalogus.nl/gebruikersonderzoek%202021 (read 2026-09-26)
- ctr-expiry-alert vng-softwarecatalogus: no to unknown. unknown: contracts are not described in the public docs; searched https://www.softwarecatalogus.nl/node/16564, https://www.softwarecatalogus.nl/node/13683, https://www.softwarecatalogus.nl/node/19703, https://www.softwarecatalogus.nl/Gebruikershandleiding_leverancier (read 2026-09-26)
- land-application-modules sap-leanix: partial to yes. https://help.sap.com/docs/leanix/ea/application-modeling-guidelines: 'Applications often consist of multiple entities or modules within a common ecosystem or platform', modeled as parent/child hierarchy, e.g. Adobe Photoshop as child of Adobe Creative Cloud (read 2026-09-26). Reached on: Application fact sheet > parent/child relations.
- land-application-owner sap-leanix: partial to yes. https://help.sap.com/docs/leanix/ea/subscription-roles: 'Define roles that map to your organization's positions, such as application owner', with subscription types 'Responsible, Accountable, Observer' per fact sheet (read 2026-09-26). Reached on: Fact sheet > Subscriptions; Administration > Subscription Roles.
- land-bulk-import sap-leanix: partial to yes. https://help.sap.com/docs/leanix/ea/importing-fact-sheet-data-through-excel-file and https://help.sap.com/docs/leanix/ea/adding-and-editing-data-in-fact-sheets: 'using the import option, you can update multiple fact sheets in bulk' via Excel export and import (read 2026-09-26). Reached on: Inventory > Import (Excel).
- land-hosting-model sap-leanix: partial to yes. https://help.sap.com/docs/leanix/ea/applications-in-reference-catalog lists application fields 'Hosting Type' and 'Hosting Description'; https://help.sap.com/docs/leanix/ea/configuring-kpis filters applications on 'Hosting Type = "Cloud"'; IT component subtypes SaaS, IaaS, PaaS, Hardware (read 2026-09-26). Reached on: Application fact sheet > Hosting Type.
- arch-scenarios sap-leanix: partial to yes. https://help.sap.com/docs/leanix/ea/sap-leanix-architecture-and-road-map-planning: 'plan your target architecture and monitor initiative progress', transformation templates and impacts; https://updates.leanix.net/announcements/plan-with-consistent-future-architecture-data-introducing-the-committed-future (2026-09-24): 'Understanding your architecture across the past, present, and future ... introd
- ctr-yearly-cost sap-leanix: partial to yes. https://help.sap.com/docs/leanix/ea/contract-extension-to-meta-model: 'Contract Licensing Cost ... Annual licensing fees', maintenance and support costs; https://help.sap.com/docs/leanix/ea/application-total-cost-of-ownership-extension: 'Gain clear visibility into costs on different levels' with reports and KPIs (read 2026-09-26). Reached on: Contract fact sheet + TCO extension reports.
- ctr-saas-spend sap-leanix: yes to partial. https://help.sap.com/docs/leanix/ea/saas-discovery: discovery helps 'Eliminate shadow IT and business-managed IT' but 'The SaaS discovery feature in SAP LeanIX does not provide insight into cost, adoptions, contracts, and other SaaS specifics'. Spend only through manually kept contract costs (read 2026-09-26). Reached on: SaaS Discovery inbox; Contract fact sheet costs.
- land-usage-record sap-leanix: partial to yes. https://help.sap.com/docs/leanix/ea/meta-model: 'An organization uses an application' as a relation between organization and application fact sheets; https://help.sap.com/docs/leanix/ea/organization-modeling-guidelines: 'Organizations are intended to address who is using certain applications' (read 2026-09-26). Reached on: Application fact sheet > Organizations relation.
- life-eol-feed sap-leanix: partial to yes. https://help.sap.com/docs/leanix/ea/it-components-in-reference-catalog: 'When you link an IT component fact sheet to a catalog item, the fact sheet stays in sync with that metadata automatically. You no longer need to track vendor lifecycle dates manually'. Requires Technology Risk and Compliance; the catalog is SAP's own, not a public feed (read 2026-09-26). Reached on: IT Component fact sheet li
- ctr-expiry-alert sap-leanix: partial to yes. https://help.sap.com/docs/leanix/ea/step-2-set-up-contract-lifecycle-automations: 'Prevent missed renewals through proactive notification workflows ... Enable timely decisions with escalation alerts before notice periods' (read 2026-09-26). Reached on: Administration > Automations (contract lifecycle).
- arch-gap-analysis bluedolphin: yes to partial. https://bluedolphin.io/capability-based-planning/: 'Run gap analyses to define a clear roadmap' and 'Identify capability gaps'. Gaps are found on the customer's own capability map; no reference architecture such as GEMMA is documented (read 2026-09-26). Reached on: Capability maps.
- comp-audit-questionnaire bluedolphin: partial to yes. https://help.bluedolphin.io/en/articles/11967524-create-a-survey: surveys 'allowing external stakeholders to contribute directly to the Enterprise Architecture repository', sent 'to multiple recipients simultaneously via email' from an object's questionnaire, answers kept on the object (read 2026-09-26). Reached on: Object > Questionnaire tab > Create survey.
- conn-register-connection bluedolphin: partial to yes. https://help.bluedolphin.io/en/articles/11967604-manage-relationship-questionnaires: a relationship carries 'a source and a target object, a type of the relationship, a lifecycle state, and a free text label', and relationship questionnaires add fields such as the standard used (read 2026-09-26). Reached on: Objects > Relationships tab; relationship questionnaire.
- ins-live-updates bluedolphin: partial to unknown. unknown: docs searched at https://help.bluedolphin.io/en/; views can be shared for collaboration (https://help.bluedolphin.io/en/articles/11967512-collaborate-on-an-architecture-view), but a list that refreshes by itself when another user changes an entry is not documented; the earlier intelligence citation alone is a claim (read 2026-09-26)
- land-register-application glpi: partial to yes. source read at 11.0.9: src/Appliance.php:46 class Appliance is GLPI's application itemtype; install/mysql/glpi-empty.sql:8935 glpi_appliances carries name, comment (description), manufacturers_id and states_id (status); src/Appliance.php:350 search option Status; supplier through the Management tab Infocom (install/mysql/glpi-empty.sql:3263 glpi_infocoms.suppliers_id) and Contract_Item (src/Applia
- land-custom-fields glpi: yes to partial. source read at 11.0.9: native custom fields exist only for admin defined custom asset types, src/Glpi/Asset/CustomFieldDefinition.php:52 child of AssetDefinition (install/mysql/glpi-empty.sql:10159 glpi_assets_customfielddefinitions keyed on assets_assetdefinitions_id), set up under Setup > Asset definitions (src/Html.php:1330). The core Appliance and Software types take no custom fields in core; 
- ctr-depreciation glpi: partial to yes. source read at 11.0.9: the financial record of any item, licences included (src/SoftwareLicense.php:245 Infocom tab), carries depreciation type, duration and coefficient (install/mysql/glpi-empty.sql:3269 sink_time, :3270 sink_type, :3271 sink_coeff); src/Infocom.php:872 Linear and degressive types and src/Infocom.php:1085 linearAmortise compute the table. Reached on: Management > Licenses > Manag
- org-merge-dry-run glpi: partial to no. source read at 11.0.9: with no merge (src/Entity.php:202 forbids merge for Entity) there is nothing to preview; the transfer (src/Transfer.php:50) runs directly without a what would change report.
- share-self-hosted topdesk: partial to yes. https://docs.topdesk.com/VA2026R3/index.html: "TOPdesk Virtual Appliance documentation", releases VA 2023 R2 to VA 2026 R3 (read 2026-09-26); https://tip.topdesk.com/c/255-va-release-q4-2026: roadmap card in column "Planned", "VA Release Q4 2026" in section "On premise - VA releases" (read 2026-09-26). Reached on: Virtual Appliance.
- ops-plugins topdesk: yes to partial. https://marketplace.topdesk.com/: "Showing all 133 results" of integrations (read 2026-09-26); https://docs.topdesk.com/en/exporting-and-importing.html: "import an action sequence example from the TOPdesk Marketplace" (read 2026-09-26). Integrations and action-sequence templates, not installable plugins. Reached on: TOPdesk Marketplace.
## Sources per system

<details><summary>vng-softwarecatalogus</summary>

```json
{
 "docs": "https://www.softwarecatalogus.nl/handleidingen_voor_gemeenten",
 "sourceRepo": null,
 "featurePage": "https://www.softwarecatalogus.nl/hoe-werkt-de-catalogus",
 "featureRequests": "https://www.softwarecatalogus.nl/gebruikersonderzoek%202021",
 "issueTracker": {
  "url": "https://github.com/VNG-Realisatie/Softwarecatalogus/issues",
  "featureLabel": "PvE wens"
 },
 "roadmap": null,
 "changelog": "https://www.softwarecatalogus.nl/Releasebrief%20GEMMA%20Softwarecatalogus%20versie%204.1",
 "apiReference": null,
 "marketplace": null,
 "pricing": null,
 "accessibilityStatement": "https://www.toegankelijkheidsverklaring.nl/register/20209",
 "securityDocs": null,
 "demoInstance": null,
 "community": null,
 "reviews": null,
 "videos": "https://www.youtube.com/channel/UCg0bWcCn9Shnt57-L7hSbow",
 "caseStudies": "https://www.softwarecatalogus.nl/praktijkvoorbeelden%20softwarecatalogus",
 "partnerDirectory": null,
 "trainingCurriculum": null,
 "jobPostings": null,
 "tenders": [
  "TenderNed 343458 Vernieuwen GEMMA Softwarecatalogus (VNG Realisatie, market consultation, 2024-07-17)",
  "TenderNed 354602, 354933, 356544 Vernieuwing Softwarecatalogus (VNG Realisatie, 2024-10 to 2024-11)",
  "TenderNed 401475 Vernieuwing Softwarecatalogus (VNG Realisatie, 2025-11-18)",
  "TenderNed 264353 functioneel beheerder GEMMA Online en Softwarecatalogus (VNG Realisatie, 2022-06-14)",
  "Requirement text naming the Softwarecatalogus as the place for supplier product information: TenderNed 418890 (Noordwijk), 417169 (Reimerswaal), 415897 (FUMO), 383984 (HLT Samen)",
  "Requirements scoping a solution by GEMMA Softwarecatalogus reference components: TenderNed 241147, 229235, 227989, 226100 (Stein)"
 ],
 "nullReasons": {
  "sourceRepo": "The live catalogue runs on Drupal 7 (per the nieuws page) and its source is not public. github.com/VNG-Realisatie/Softwarecatalogus holds the successor build, not the incumbent.",
  "roadmap": "FAQ E14 points to a homepage block 'Binnenkort in de Softwarecatalogus', which is absent from today's homepage.",
  "apiReference": "https://www.softwarecatalogus.nl/api returns only 'Services Endpoint api has been setup successfully.'; no API documentation for the incumbent exists. The API specification on vng-realisatie.github.io describes the successor.",
  "marketplace": "No plugin or extension marketplace; the catalogue is a single hosted service.",
  "pricing": "No price or fee page found; no page states the service is free either.",
  "securityDocs": "Only a privacy statement (Privacyverklaring softwarecatalogus) exists; no security documentation found.",
  "demoInstance": "No demo or sandbox; the public site is browseable without login but no demo login is offered.",
  "community": "No forum for the incumbent; contact runs through softwarecatalogus@vng.nl.",
  "reviews": "No third-party review listings found for a free public-sector catalogue.",
  "partnerDirectory": "No implementation partners; the supplier list at /leveranciers is catalogue content, not a partner directory.",
  "trainingCurriculum": "Only manuals and FAQ; no training programme found.",
  "jobPostings": "vng.nl/artikelen/werken-bij-de-vng is linked from the footer but answered 403 to scripted reads."
 },
 "readHow": "curl with a browser user agent on 2026-09-26: every non-null URL returned HTTP 200 (docs, featurePage, featureRequests, changelog, caseStudies, videos, accessibilityStatement, issueTracker). The accessibility statement is status C, last updated 02-04-2026. gh api confirmed the GitHub repo (pushed 2026-02-26, 209 open issues) and its label 'PvE wens'. The GitHub issue tracker and label belong to the successor project, whose PvE wensen describe what the incumbent lacks. vng.nl pages answered 403; gemmaonline.nl answered a JavaScript challenge and was not read. Ruling 2026-09-26: the column rests on the live softwarecatalogus.nl (the old Drupal 7 build) only; the successor build on GitHub is our own work, so nothing from that repo counts as incumbent evidence."
}
```
</details>

<details><summary>sap-leanix</summary>

```json
{
 "docs": "https://help.sap.com/docs/leanix/ea",
 "sourceRepo": null,
 "featurePage": "https://www.leanix.net/en/products/application-portfolio-management",
 "featureRequests": "https://roadmap.leanix.net/",
 "issueTracker": null,
 "roadmap": "https://roadmap.leanix.net/",
 "changelog": "https://updates.leanix.net/",
 "apiReference": "https://help.sap.com/docs/leanix/ea/sap-leanix-apis",
 "marketplace": "https://exthub.leanix.net/en",
 "pricing": "https://www.leanix.net/en/enterprise-architecture/pricing",
 "accessibilityStatement": "https://www.leanix.net/en/enterprise-architecture/accessibility",
 "securityDocs": "https://www.leanix.net/en/products/security-and-trust",
 "demoInstance": null,
 "community": "https://community.leanix.net/",
 "reviews": "https://www.peerspot.com/products/leanix-reviews",
 "videos": "https://www.youtube.com/@SAPLeanIX",
 "caseStudies": "https://www.leanix.net/en/customers/success-stories",
 "partnerDirectory": null,
 "trainingCurriculum": "https://learning.sap.com/products/business-transformation-management/leanix",
 "jobPostings": null,
 "tenders": null,
 "nullReasons": {
  "sourceRepo": "Closed source SaaS; only a public reporting library exists (github.com/leanix/leanix-reporting, named in https://help.sap.com/docs/leanix/ea/reporting-framework-and-cli), not the product source.",
  "issueTracker": "No public issue tracker; bugs and configuration requests go to SAP for Me, which needs a login (stated in the 2026 product update newsletters on updates.leanix.net).",
  "demoInstance": "No public demo instance; https://www.leanix.net/en/demo-eam is a demo request form, and sandbox workspaces are a paid add on.",
  "partnerDirectory": "https://www.leanix.net/en/partner-program explains the partner program but no browsable partner directory was found; /en/partner and /en/partners/find-a-partner answer 404.",
  "jobPostings": "LeanIX jobs are listed on jobs.sap.com (linked from the LeanIX home page), which answered 403 to scripted reads, so it could not be confirmed today.",
  "tenders": "no tender in the intelligence database names LeanIX in its name, description or requirement text (searched 2026-09-26); category tenders for architecture tools (Helmond 398728, Breda 413833, Noord-Brabant 434026, Zutphen 363416, Apeldoorn 321765) name no product"
 },
 "readHow": "All checks on 2026-09-26. docs: help.sap.com is a JavaScript app, so the 663 pages of the LeanIX EA deliverable were read in full through the portal's public JSON endpoints (http.svc/deliverableMetadata and http.svc/pagecontent, curl, HTTP 200) and cited by their readable URLs; docs-eam.leanix.net and docs.leanix.net redirect there (curl -L, 200). changelog: updates.leanix.net (LaunchNotes) index pages 1 to 25 and all 171 announcements from pages 1 to 17 (Sept 2025 to Sept 2026) fetched with curl, 200. roadmap and featureRequests: roadmap.leanix.net is a Productboard portal whose card data (392 cards, Voting, In progress, On roadmap, Released) is embedded in the page and was parsed; new idea submissions are allowed per the portal config and the product updates say to share feature ideas there; card URLs follow the /c/<id>-<slug> form the vendor uses inside its own card texts; ideas.leanix.net did not resolve (curl 000); Productboard answers 200 for any path so card paths were confirmed only through the embedded data. featurePage, pricing, accessibilityStatement, securityDocs, caseStudies: curl 200 on links taken from the leanix.net home page (pricing gives the model, per application, no public prices; the accessibility page is titled 'Accessibility Statement'). apiReference: help page read through the JSON endpoint; the OpenAPI explorer itself is inside a workspace behind login. marketplace: store.leanix.net redirects to exthub.leanix.net/en, curl 200. community: curl 200. reviews: peerspot page title 'LeanIX reviews 2026', curl 200; Gartner Peer Insights, G2 and TrustRadius answered 403. videos: YouTube page title 'SAP LeanIX - YouTube', curl 200. trainingCurriculum: learning.sap.com, curl 200. Also read: www.leanix.net/en/legal/commercial and its PDFs Metrics-and-Feature-List-EAM-SAP-LeanIX-v3.1.pdf and Operational-Terms-Exhibit-v.2.0.pdf (curl 200, text extracted). Not readable: www.sap.com trust center and accessibility pages (403), jobs.sap.com (403), g2.com, gartner.com, trustradius.com (403). The browser connection browser-3 was used only to discover the help portal's JSON endpoints; no login and no trial were used. Ruling 2026-09-26: LeanIX was read through help.sap.com public JSON endpoints and the Productboard roadmap card data."
}
```
</details>

<details><summary>bluedolphin</summary>

```json
{
 "docs": "https://help.bluedolphin.io/en/",
 "sourceRepo": null,
 "featurePage": "https://bluedolphin.io/products/",
 "featureRequests": null,
 "issueTracker": null,
 "roadmap": null,
 "changelog": "https://bluedolphin.io/product-news/",
 "apiReference": "https://public-api.eu.bluedolphin.app/swagger/index.html",
 "marketplace": null,
 "pricing": "https://bluedolphin.io/pricing/",
 "accessibilityStatement": null,
 "securityDocs": "https://bluedolphin.io/pricing/",
 "demoInstance": null,
 "community": "https://community.bluedolphin.io/",
 "reviews": "https://www.peerspot.com/products/bluedolphin-reviews",
 "videos": "https://www.youtube.com/@bluedolphinhq",
 "caseStudies": "https://bluedolphin.io/customer-stories/",
 "partnerDirectory": null,
 "trainingCurriculum": "https://bluedolphin.io/academy/",
 "jobPostings": null,
 "tenders": [
  "TenderNed 421044 Tactisch beheer Blue Dolphin (Provincie Noord-Brabant, 2026-04-16)",
  "TenderNed 367217 Tactisch beheerder Blue Dolphin (Provincie Noord-Brabant, 2025-02-11)",
  "TenderNed 227678 onderhandse gunning Architectuurtool (Amersfoort, 2021-05-12), description names BlueDolphin"
 ],
 "nullReasons": {
  "sourceRepo": "Closed source SaaS; no public repository found.",
  "featureRequests": "No public ideas portal found; the product news page and the success page mention no ideas channel, and the community (Hivebrite) needs a login for most content.",
  "issueTracker": "No public issue tracker; support requests go through the help center and in app chat.",
  "roadmap": "No public roadmap found; https://bluedolphin.io/success/ says upcoming features are shown in live quarterly webinars for customers.",
  "marketplace": "The integrations Marketplace is inside the product (paid add on, https://help.bluedolphin.io/en/articles/11967779-add-an-integration-in-bluedolphin); the Microsoft marketplace listings found by search answered 403 to scripted reads.",
  "accessibilityStatement": "No accessibility statement or VPAT found on bluedolphin.io or in the help center.",
  "demoInstance": "No public demo instance; a free trial needs a sign up (https://bluedolphin.app/free-trial/) and demos are booked through a form.",
  "partnerDirectory": "https://bluedolphin.io/partners/ describes the partner program and shows logos without a browsable directory of partners.",
  "jobPostings": "careers.bluedolphin.io redirects (301) to the LinkedIn company page, which was not read."
 },
 "readHow": "All checks on 2026-09-26. The vendor rebranded from ValueBlue to BlueDolphin in April 2026: support.valueblue.nl no longer resolves (DNS ENOTFOUND), valueblue.zendesk.com answers 403 with a Cloudflare challenge (also in the headless browser-3, so it was left), and www.valueblue.com fails the TLS handshake. docs: help.bluedolphin.io sitemap.xml read with curl (200) and all 267 English articles downloaded with curl (200) and grepped; every cited help URL was checked against that sitemap. bluedolphin.io answers 403 to curl, so its pages were read with WebFetch (home, products, pricing, product-news, success, integrations-partners, capability-based-planning, application-portfolio-management-application-rationalization, customer-stories and two municipality stories, academy, partners, and the product update posts of October, November and December 2025 and February, May, June and July 2026); its post, page and customer story sitemaps were read with curl (200). apiReference: Swagger at public-api.eu.bluedolphin.app answered 200 to curl and is named in the help center quick start guide. securityDocs: the pricing page lists 'SOC 2 Certified' and 'ISO 27001 Certified', BYOK and data center localization; no separate trust page was found. community: WebFetch, Hivebrite platform, mostly behind login. reviews: peerspot page, curl 200; Capterra and G2 answered 403. videos: YouTube page title 'BlueDolphin HQ - YouTube', curl 200. A third party README (github.com/Gemeente-Delft/Gemeentelijk-Gegevensmodel, raw file via curl 200) was read for the GGM row. Not readable: valueblue.zendesk.com, support.valueblue.nl, www.valueblue.com, capterra.com, g2.com, the Microsoft marketplace listings, and the LinkedIn careers target. No login and no trial were used. Ruling 2026-09-26: BlueDolphin was read from help.bluedolphin.io; ValueBlue rebranded in April 2026 and the old support domains are dead or challenged."
}
```
</details>

<details><summary>glpi</summary>

```json
{
 "docs": "https://glpi-user-documentation.readthedocs.io/",
 "sourceRepo": "https://github.com/glpi-project/glpi (tag 11.0.9, 2a44dd15)",
 "featurePage": "https://glpi-project.org/features/",
 "featureRequests": "https://github.com/glpi-project/roadmap/discussions",
 "issueTracker": {
  "url": "https://github.com/glpi-project/glpi/issues",
  "featureLabel": "feature suggestion"
 },
 "roadmap": "https://glpi-project.org/roadmap/",
 "changelog": "https://github.com/glpi-project/glpi/blob/11.0.9/CHANGELOG.md",
 "apiReference": "https://github.com/glpi-project/glpi/blob/11.0.9/apirest.md",
 "marketplace": "https://plugins.glpi-project.org/",
 "pricing": "https://glpi-project.org/pricing/",
 "accessibilityStatement": null,
 "securityDocs": "https://www.glpi-project.org/en/security-policy/",
 "demoInstance": null,
 "community": "https://forum.glpi-project.org/",
 "reviews": null,
 "videos": "https://www.youtube.com/playlist?list=PLUMG2P30gRaHYVZwtqLdRIe2DtkDkNG_s",
 "caseStudies": "https://glpi-project.org/customers/",
 "partnerDirectory": "https://glpi-project.org/partners/",
 "trainingCurriculum": "https://www.glpi-project.org/en/trainings/",
 "jobPostings": null,
 "tenders": [
  "No TenderNed tender names GLPI (name, description and requirement text searched 2026-09-26)",
  "portugal-base 7721/2025 Renovacao de Licencas de Software GLPI e Fortinet (ANQEP, 2025-03-26)",
  "spain-placsp ES-PLACSP-19542624 official plugins for the GLPI instance used by INTEF (2026-04-22)"
 ],
 "nullReasons": {
  "accessibilityStatement": "no statement found: https://glpi-project.org/accessibility/ and /accessibility-statement/ return 404 and the pricing and home pages link none.",
  "demoInstance": "no public demo: https://glpi-project.org/demo/ returns 404; the pricing page offers only a 45 day GLPI Network trial behind registration (https://myaccount.glpi-network.cloud/register.php), which readers may not open.",
  "reviews": "G2 (https://www.g2.com/products/glpi/reviews), Capterra, Gartner Peer Insights, TrustRadius, SourceForge and AlternativeTo all return 403 to curl and WebFetch, so none could be confirmed.",
  "jobPostings": "the GLPI home page links https://www.welcometothejungle.com/fr/companies/teclib, which returns 403 to non-browser clients; https://www.teclib.com/en/careers/ redirects to the GLPI home page, so no job list was confirmed."
 },
 "readHow": "2026-09-26: curl -sIL with a browser user agent returned 200 for docs, sourceRepo, featurePage (title 'Discover GLPI features'), issueTracker, changelog and apiReference at tag 11.0.9, marketplace, pricing, securityDocs, community (title 'Forum GLPI-Project'), videos (playlist title 'GLPI Success Stories'), caseStudies, partnerDirectory, trainingCurriculum; WebFetch confirmed content of pricing (GLPI Network public cloud 19 EUR per user per month, private cloud 21 EUR, self hosted Basic 100 EUR to Enterprise 4,500 EUR per month), roadmap (community roadmap pointing to GitHub discussions), featureRequests (suggest.glpi-project.org 301 redirects to github.com/glpi-project/roadmap/discussions, 'Ideas and feature requests' category, 118 discussions listed through the GitHub GraphQL API), marketplace, customers, partners (searchable by country) and trainings (four courses, no certification). github.com/glpi-project/glpi/discussions returns 404, so the roadmap repository is the feature channel. featureLabel read from the GitHub labels API (labels 'feature suggestion' and 'enhancement'). Plugin repositories read at their release tags: github.com/pluginsGLPI/datainjection 2.15.11, github.com/pluginsGLPI/fields 1.24.5, github.com/yild/gdprropa 1.0.3 (declares GLPI 10 only)."
}
```
</details>

<details><summary>topdesk</summary>

```json
{
 "docs": "https://docs.topdesk.com/",
 "sourceRepo": null,
 "featurePage": "https://www.topdesk.com/en/features/",
 "featureRequests": "https://tip.topdesk.com/",
 "issueTracker": null,
 "roadmap": "https://tip.topdesk.com/",
 "changelog": "https://releasenotes.topdesk.com/",
 "apiReference": "https://developers.topdesk.com/",
 "marketplace": "https://marketplace.topdesk.com/",
 "pricing": "https://www.topdesk.com/en/pricing/",
 "accessibilityStatement": "https://www.topdesk.com/en/accessibility/",
 "securityDocs": "https://docs.topdesk.com/en/security.html",
 "demoInstance": null,
 "community": "https://community.topdesk.com/",
 "reviews": null,
 "videos": "https://www.topdesk.com/en/demo/",
 "caseStudies": "https://www.topdesk.com/en/customer-stories/",
 "partnerDirectory": null,
 "trainingCurriculum": null,
 "jobPostings": "https://careers.topdesk.com/",
 "tenders": [
  "TenderNed 399078 Vrijwillige transparantie TOPdesk MGR (Rijk van Nijmegen, 2025-10-31)",
  "TenderNed 402170 Service- en vastgoed management systeem (Velsen, 2025-11-21): requirements REQ6, REQ12, REQ15 name integration with OGD/TOPdesk",
  "TenderNed 206168 and 219511 TOPdesk migration (Amsterdam, 2020 to 2021)",
  "TenderNed 324002 and 237630 TOPdesk specialist hire (Zorginstituut Nederland)"
 ],
 "nullReasons": {
  "sourceRepo": "TOPdesk is closed source.",
  "issueTracker": "No public issue tracker; support runs through My TOPdesk (login). Public input goes through the roadmap portal tip.topdesk.com.",
  "demoInstance": "No public demo instance; a community question about a trial (community.topdesk.com/q-a-129/topdesk-trial-version-personal-instance-974) shows trials run through sales.",
  "reviews": "G2 (g2.com/products/topdesk/reviews) and Capterra answered 403 to scripted reads; not confirmed.",
  "partnerDirectory": "www.topdesk.com/en/partners/ answered 404 and no partner directory is linked from the English site.",
  "trainingCurriculum": "www.topdesk.com/en/training/ answered 404; only consultancy services are linked (www.topdesk.com/en/services/consultancy/)."
 },
 "readHow": "curl with a browser user agent on 2026-09-26, all non-null URLs HTTP 200. docs.topdesk.com was read through its full-text search index en/js/fuzzydata.js (1,532 sections, 987 pages); every docs page cited in the pack was re-fetched with HTTP 200. tip.topdesk.com (Productboard public roadmap, columns Under consideration, Planned, Building, Launched) was parsed from the page's embedded JSON, 185 cards. releasenotes.topdesk.com is a JavaScript app whose entries were not read. community.topdesk.com/ideas answered 403; the community has no ideas board, ideas go to tip.topdesk.com per docs.topdesk.com/en/product-updates.html. docs.topdesk.com also carries Virtual Appliance (on-premises) documentation per release."
}
```
</details>


🤖 Generated with [Claude Code](https://claude.com/claude-code)

## Reviews

(geen)
