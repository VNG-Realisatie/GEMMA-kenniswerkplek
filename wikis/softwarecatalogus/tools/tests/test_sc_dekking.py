"""tools/dekking.py: dekking van bronnen, specificaties en links, op een kleine wiki in een tijdelijke map."""
import importlib.util
import json
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("sc_dekking", Path(__file__).resolve().parents[1] / "dekking.py")
dekking = importlib.util.module_from_spec(_spec)
sys.modules["sc_dekking"] = dekking  # een dataclass zoekt zijn module op
_spec.loader.exec_module(dekking)

PVE = "## PvE\n\n| ID | Titel |\n| --- | --- |\n| 1 | a |\n| 50 | c |\n"
SPEC = """---
id: x
type: specificaties
pve:
- '1'
---

# X

![Swimlane](platen/x-proces.svg)

## Groep

### 1 Titel

| Kenmerk | Waarde |
|---|---|
| PvE 1 | "tekst" |
| Omschrijving | o |
| Informatiemodel | [m](../bronduidingen/modellen/m.md) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld (gebruikersaccounts: baseline) |
| Bronnen | [#3](../bronduidingen/issues/3.md) |

**Acceptatiecriteria**

- Een criterium ([PvE 1](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een besluit zonder verwijzing.
- Afgeleid *(afgeleid: reden; [#4](../bronduidingen/issues/4.md), Inzichten)*.

**Conflicten**

Geen.
"""


def _wiki(tmp_path: Path, **extra) -> Path:
    w = tmp_path
    for d in ("bronnen/github/2026-11-26/pve", "bronnen/documenten/doc-1", "bronnen/modellen/m", "bronduidingen/issues",
              "bronduidingen/documenten", "bronduidingen/modellen", "specificaties/platen", "docs", "plannen"):
        (w / d).mkdir(parents=True)
    (w / "bronnen/github/2026-11-26/pve/pve.md").write_text(PVE)
    issues = [{"number": 3, "project": {"PvE": 1.0}, "parent": None}, {"number": 4, "project": {"PvE": 1.0}, "parent": None},
              {"number": 5, "project": None, "parent": {"number": 3}}, {"number": 9, "project": {"PvE": 50.0}, "parent": None}]
    (w / "bronnen/github/2026-11-26/issues.json").write_text(json.dumps(issues))
    for n, c in ((3, "goedgekeurd"), (4, "twijfel"), (5, "geen-specificatie")):
        (w / f"bronduidingen/issues/{n}.md").write_text(f"---\nissue: {n}\ncategorie: {c}\n---\n\n# #{n}\n")
    (w / "bronduidingen/documenten/doc-1.md").write_text("# d\n")
    (w / "bronduidingen/documenten/pve-bijlage-1-2.md").write_text("# pve\n")
    (w / "bronduidingen/modellen/m.md").write_text("# m\n")
    (w / "specificaties/x.md").write_text(SPEC)
    (w / "specificaties/platen/x-proces.svg").write_text("<svg/>")
    (w / "specificaties/begrippen.md").write_text("# B\n")
    (w / "docs/issues.md").write_text("# Issues\n")
    return w


def _run(w: Path):
    return dekking.controleer(w, "2026-11-26")


def test_volledige_wiki_heeft_geen_fouten(tmp_path):
    assert _run(_wiki(tmp_path)).fouten == []


def test_pve_zonder_specificatie_is_fout_maar_overgeslagen_groep_niet(tmp_path):
    w = _wiki(tmp_path)
    pve = w / "bronnen/github/2026-11-26/pve/pve.md"
    pve.write_text(pve.read_text() + "| 2 | b |\n| 12a | d |\n")
    fouten = _run(w).fouten
    assert any("PvE 2 " in f for f in fouten)
    assert any("PvE 12a " in f for f in fouten)  # 12a hoort bij 12, niet bij een overgeslagen groep
    assert not any("PvE 50 " in f for f in fouten)  # IBD wensen: overgeslagen


def test_issue_zonder_bronduiding_en_sub_issue_via_ouder(tmp_path):
    w = _wiki(tmp_path)
    (w / "bronduidingen/issues/5.md").unlink()
    fouten = _run(w).fouten
    assert any("issue #5 (PvE 1)" in f for f in fouten)
    assert not any("#9" in f for f in fouten)  # overgeslagen groep


def test_categorie_en_bestandsnaam(tmp_path):
    w = _wiki(tmp_path)
    (w / "bronduidingen/issues/4.md").write_text("---\nissue: 4\ncategorie: bijna\n---\n")
    (w / "bronduidingen/issues/3.md").write_text("---\nissue: 7\ncategorie: goedgekeurd\n---\n")
    fouten = _run(w).fouten
    assert any("4.md: categorie 'bijna'" in f for f in fouten)
    assert any("3.md: veld issue" in f for f in fouten)


def test_document_zonder_bronduiding(tmp_path):
    w = _wiki(tmp_path)
    (w / "bronduidingen/documenten/doc-1.md").unlink()
    assert any("bronnen/documenten/doc-1" in f for f in _run(w).fouten)


def test_opgevolgde_versie_heeft_geen_bronduiding_nodig(tmp_path):
    w = _wiki(tmp_path)
    (w / "bronnen/modellen/m-2").mkdir()
    (w / "bronnen/modellen/m-2/manifest.json").write_text(json.dumps({"vorige": "m"}))
    (w / "bronduidingen/modellen/m.md").rename(w / "bronduidingen/modellen/m-2.md")
    assert not any("bronnen/modellen" in f for f in _run(w).fouten)
    (w / "bronnen/modellen/m-2/manifest.json").write_text("{}")
    assert any("bronnen/modellen/m:" in f for f in _run(w).fouten)

def test_status_toelichting_mag_maar_onbekende_status_niet(tmp_path):
    w = _wiki(tmp_path)
    assert not any("status" in f for f in _run(w).fouten)
    (w / "specificaties/x.md").write_text(SPEC.replace("voorgesteld (gebruikersaccounts: baseline)", "klaar"))
    assert any("status 'klaar'" in f for f in _run(w).fouten)


def test_eis_zonder_criteria_of_kenmerk(tmp_path):
    w = _wiki(tmp_path)
    kaal = SPEC.replace("- Een criterium ([PvE 1](../bronduidingen/documenten/pve-bijlage-1-2.md)).\n", "")
    kaal = kaal.replace("- Een besluit zonder verwijzing.\n", "").replace("- Afgeleid *(afgeleid: reden; [#4](../bronduidingen/issues/4.md), Inzichten)*.\n", "")
    (w / "specificaties/x.md").write_text(kaal.replace("| Prioriteit | Eis |\n", ""))
    fouten = _run(w).fouten
    assert any("geen acceptatiecriteria" in f for f in fouten)
    assert any("kenmerk Prioriteit" in f for f in fouten)


def test_goedgekeurd_issue_moet_in_specificatie_of_achtergrond(tmp_path):
    w = _wiki(tmp_path)
    (w / "specificaties/x.md").write_text(SPEC.replace("[#3](../bronduidingen/issues/3.md)", "[m](../bronduidingen/modellen/m.md)"))
    assert any("goedgekeurd issue #3" in f for f in _run(w).fouten)
    (w / "docs/issues.md").write_text("# Issues\n\nZie [#3](../bronduidingen/issues/3.md).\n")
    res = _run(w)
    assert not any("issue #3" in f for f in res.fouten)
    assert any("#3" in m for m in res.meldingen)


def test_afgeleid_criterium_mag_twijfelissue_noemen_ander_criterium_geeft_melding(tmp_path):
    res = _run(_wiki(tmp_path))
    assert not any("#4" in m for m in res.meldingen)
    w = _wiki(tmp_path / "b")
    (w / "specificaties/x.md").write_text(SPEC.replace("- Een besluit zonder verwijzing.", "- Zo ([#4](../bronduidingen/issues/4.md))."))
    assert any("#4 (twijfel)" in m for m in _run(w).meldingen)


def test_criteria_zonder_verwijzing_worden_geteld(tmp_path):
    res = _run(_wiki(tmp_path))
    assert res.cijfers["acceptatiecriteria"] == 3
    assert res.cijfers["  waarvan afgeleid"] == 1
    assert res.cijfers["  waarvan zonder verwijzing (besluit van de redacteur)"] == 1


def test_kapotte_links_en_ankers(tmp_path):
    w = _wiki(tmp_path)
    (w / "docs/issues.md").write_text(
        "# Issues\n\n## Een kop – met streep\n\n[a](../bronduidingen/issues/99.md) [b](#een-kop--met-streep) [c](#niet) "
        "[d](../specificaties/x.md#1-titel) [e](../specificaties/x.md#9-weg) [f](https://x.nl/a.md) `[g](weg.md)`\n"
        "```\n[h](weg.md)\n```\n")
    fouten = [f for f in _run(w).fouten if "link" in f]
    assert len(fouten) == 3
    assert any("99.md" in f for f in fouten)
    assert any("#niet" in f for f in fouten)
    assert any("#9-weg" in f for f in fouten)


def test_slug_en_dubbele_koppen():
    assert dekking.slug("12a Exporteren naar een spreadsheet") == "12a-exporteren-naar-een-spreadsheet"
    assert dekking.slug("Eis 2: *API's* (`x`)") == "eis-2-apis-x"
    assert dekking.ankers("# A\n## A\n```\n# C\n```\n") == {"a", "a-1"}


def test_criteria_in_clusters_horen_bij_een_eis(tmp_path):
    w = _wiki(tmp_path)
    lijst = SPEC[SPEC.index("- Een criterium"):SPEC.index("**Conflicten**")]
    clusters = "\n## Acceptatiecriteria\n\n### 1. Onderwerp (rol; PvE 1)\n\n#### C1 Iets doen\n\nEis.\n\n- punt;\n\n#### C2 Iets anders\n\nEis.\n"
    spec = SPEC.replace(lijst, "- [C1 Iets doen](#c1-iets-doen)\n- [C2 Iets anders](#c2-iets-anders)\n\n") + clusters + "\nBronnen: [doc](../bronduidingen/documenten/doc-1.md).\n"
    (w / "specificaties/x.md").write_text(spec)
    res = _run(w)
    assert res.fouten == [] and res.cijfers["acceptatiecriteria"] == 2 and res.cijfers["eisen in specificaties"] == 1
    (w / "specificaties/x.md").write_text(spec.replace("- [C2 Iets anders](#c2-iets-anders)\n", "") + "\n#### C1 Dubbel\n")
    fouten = "\n".join(_run(w).fouten)
    assert "criterium C2 Iets anders staat bij geen enkele eis" in fouten and "criterium C1 komt meer dan eens voor" in fouten


def test_geen_swimlane_of_bronlink(tmp_path):
    w = _wiki(tmp_path)
    (w / "specificaties/x.md").write_text(SPEC.replace("![Swimlane](platen/x-proces.svg)", ""))
    assert any("geen swimlane" in f for f in _run(w).fouten)
