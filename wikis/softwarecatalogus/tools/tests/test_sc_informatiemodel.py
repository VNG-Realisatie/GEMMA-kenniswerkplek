"""tools/informatiemodel.py: YAML controleren, renderen (pagina's en platen) en de Archi-id's controleren, op een kleine wiki in een tijdelijke map."""
import importlib.util
import json
import shutil
import sys
from pathlib import Path

import pytest
import yaml

_spec = importlib.util.spec_from_file_location("sc_informatiemodel", Path(__file__).resolve().parents[1] / "informatiemodel.py")
im = importlib.util.module_from_spec(_spec)
sys.modules["sc_informatiemodel"] = im  # een dataclass zoekt zijn module op
_spec.loader.exec_module(im)

PAGINA = {
    "titel": "Informatiemodel", "bijgewerkt": "2026-01-01", "inleiding": ["Inleiding."],
    "secties": [{"kop": "Organisatie", "bestand": "organisatie"}, {"kop": "Waardenlijsten", "bestand": None}],
    "waardenlijsten_tekst": ["Slot."],
    "giv_pagina": {"titel": "Afbeelding op het GIV", "bijgewerkt": "2026-01-01", "inleiding": ["Naar het GIV."]},
    "ux_pagina": {"titel": "UX-teksten", "bijgewerkt": "2026-01-01", "inleiding": ["De teksten."]},
    "aanvullingen_pagina": {"titel": "Eisen aan het logisch model", "bijgewerkt": "2026-01-01", "inleiding": ["Wat het model niet zegt."]},
}
ORGANISATIE = {"tekst": ["Uitleg."], "begrippen": [
    {"id": "organisatie", "naam": "Organisatie", "soort": "entiteit", "archi": "id-a", "definitie": "Een d.", "bron": "[m](../x.md)", "andere_termen": "GIV: x"},
    {"id": "type", "naam": "Type", "soort": "waardenlijst", "beheer": "vast", "archi": ["id-b"], "definitie": "d", "bron": "b"},
    {"id": "gemeente", "naam": "Gemeente", "soort": "waarde", "van": "type", "definitie": "d", "bron": "b"},
]}
def wiki(tmp_path, organisatie=ORGANISATIE):
    (tmp_path / "werkwijze" / "informatiemodel").mkdir(parents=True)
    (tmp_path / "werkwijze" / "informatiemodel" / "pagina.yaml").write_text(yaml.safe_dump(PAGINA))
    (tmp_path / "werkwijze" / "informatiemodel" / "organisatie.yaml").write_text(yaml.safe_dump(organisatie))
    m = tmp_path / "bronnen" / "modellen" / "softwarecatalogus-archi-2026-01-01"
    m.mkdir(parents=True)
    namen = {"id-a": "Organisatie", "id-b": "Type", "id-c": "Sector", "id-d": "Buiten view"}
    elementen = {i: {"naam": n, "type": "data-object"} for i, n in namen.items()}
    (m / "softwarecatalogus.json").write_text(json.dumps({"data": {"elementen": elementen, "relaties": {"id-r": {"naam": ""}}}}))
    return tmp_path


def test_render_geeft_kop_per_entiteit_en_een_waardenlijsttabel_met_de_waarden_eronder(tmp_path):
    uit = im.render(im.laad(wiki(tmp_path)))
    assert "### Organisatie\n\n*Entiteit.* Een d.\n\nBron: [m](../x.md)\n\nAndere termen: GIV: x\n" in uit
    assert "### Waardenlijsten in Organisatie\n\n| Waardenlijst en waarden | Definitie | Beheer | Bron |\n|---|---|---|---|\n| Type | d | vast | b |\n| Type: Gemeente | d | | b |\n" in uit
    assert "## Waardenlijsten\n\nSlot.\n" in uit and uit.endswith("\n") and not uit.endswith("\n\n")
    assert im.MARKERING in uit


def test_relaties_in_een_eigen_alfabetische_tabel_met_hun_attributen_eronder(tmp_path):
    org = {"begrippen": [
        {"id": "z", "naam": "Zit in", "soort": "relatie", "definitie": "d", "bron": "b"},
        {"id": "a", "naam": "Aanbiedt", "soort": "relatie", "definitie": "d", "bron": "b", "andere_termen": "GIV: y", "attributen": [
            {"id": "i", "naam": "Indicatie", "definitie": "d.", "type": "ja/nee", "kardinaliteit": "1", "bron": "b"},
        ]},
    ]}
    uit = im.render(im.laad(wiki(tmp_path, org)))
    assert "### Relaties in Organisatie\n\n| Relatie | Definitie | Bron |\n|---|---|---|\n| Aanbiedt | d *Andere termen:* GIV: y | b |\n| Zit in | d | b |\n" in uit
    assert "#### Attributen van Aanbiedt\n\n| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |\n|---|---|---|---|\n| Indicatie | d. | ja/nee, 1 | b |\n" in uit
    assert "### Zit in" not in uit


def test_structuurfouten(tmp_path):
    slecht = {"begrippen": [
        {"id": "a", "naam": "A", "soort": "ding", "definitie": "d", "bron": "b"},
        {"id": "a", "naam": "A2", "soort": "waarde", "van": "bestaat-niet", "definitie": "d", "bron": ""},
        {"id": "l", "naam": "L", "soort": "waardenlijst", "definitie": "d", "bron": "b"},
        {"id": "m", "naam": "M", "soort": "waardenlijst", "beheer": "iemand", "definitie": "d", "bron": "b"},
        {"id": "e", "naam": "E", "soort": "entiteit", "beheer": "vast", "definitie": "d", "bron": "b"},
    ]}
    fouten = "\n".join(im.controleer_model(im.laad(wiki(tmp_path, slecht))))
    assert "onbekende soort" in fouten and "twee keer" in fouten and "bron ontbreekt" in fouten and "'van'" in fouten
    assert "L: veld beheer" in fouten and "onbekend beheer" in fouten and "E: veld beheer" in fouten


def test_attributen_worden_gecontroleerd_gerenderd_en_tellen_mee_in_de_dekking(tmp_path):
    org = {"begrippen": [
        {"id": "organisatie", "naam": "Organisatie", "soort": "entiteit", "archi": "id-a", "definitie": "d", "bron": "b", "attributen": [
            {"id": "n", "naam": "Naam", "definitie": "d.", "type": "tekst", "kardinaliteit": "1", "bron": "b", "andere_termen": "GIV: n"},
            {"id": "t", "naam": "Type", "groep": "G", "definitie": "d.", "regel": "r.", "type": "waardenlijst", "waardenlijst": "type", "kardinaliteit": "?..1", "bron": "b", "archi": "id-c"},
        ]},
        {"id": "type", "naam": "Soorten", "soort": "waardenlijst", "beheer": "GEMMA", "archi": "id-b", "definitie": "d", "bron": "b"},
    ]}
    root = wiki(tmp_path, org)
    model = im.laad(root)
    assert im.controleer_model(model) == []
    uit = im.render(model)
    assert "| G: Type | d. r. | waardenlijst Soorten, ?..1 | b |\n| Naam | d. *Andere termen:* GIV: n | tekst, 1 | b |\n" in uit
    assert im.dekking(model, im.archi_bekend(im.nieuwste_archi(root))) == []


def test_attribuutfouten(tmp_path):
    org = {"begrippen": [{"id": "a", "naam": "A", "soort": "entiteit", "definitie": "d", "bron": "b", "attributen": [
        {"id": "x", "naam": "X", "definitie": "d", "type": "ding", "kardinaliteit": "2", "bron": "b"},
        {"id": "x", "naam": "Y", "definitie": "d", "type": "waardenlijst", "waardenlijst": "a", "kardinaliteit": "1", "bron": "b"},
        {"id": "z", "naam": "Z", "definitie": "d", "type": "waardenlijst", "kardinaliteit": "0..*", "bron": ""},
    ]}]}
    fouten = "\n".join(im.controleer_model(im.laad(wiki(tmp_path, org))))
    for deel in ("onbekend type", "onbekende kardinaliteit", "twee keer", "geen waardenlijst", "precies bij type", "bron ontbreekt"):
        assert deel in fouten


def test_dekking_meldt_een_archi_id_dat_niet_meer_bestaat_maar_laat_een_nieuw_element_en_een_relatie_toe(tmp_path):
    org = {"begrippen": [
        {"id": "x", "naam": "X", "soort": "entiteit", "archi": "id-zz", "definitie": "d", "bron": "b"},
        {"id": "y", "naam": "Y", "soort": "entiteit", "definitie": "d", "bron": "b"},
        {"id": "r", "naam": "R", "soort": "relatie", "archi": ["id-r", "id-gone"], "definitie": "d", "bron": "b"},
    ]}
    root = wiki(tmp_path, org)
    assert im.dekking(im.laad(root), im.archi_bekend(im.nieuwste_archi(root))) == [
        "X: Archi-id id-zz bestaat niet in het Archi-model", "R: Archi-id id-gone bestaat niet in het Archi-model"]


# De organisatie van het GIV-Gemeenten: specialisaties met generalisatie, relaties met uiteinden, een regel, giv en vastlegging.
GIV_MODEL = {"tekst": ["Uitleg."], "begrippen": [
    {"id": "organisatie", "naam": "Organisatie", "soort": "entiteit", "definitie": "d", "bron": "b", "attributen": [
        {"id": "n", "naam": "Organisatienaam", "definitie": "d.", "type": "tekst", "kardinaliteit": "1", "bron": "b", "giv": {"element": "organisatienaam"}},
        {"id": "k", "naam": "Korte beschrijving", "definitie": "d.", "type": "tekst", "kardinaliteit": "0..1", "bron": "b",
         "vastlegging": "Platte tekst, ten hoogste 300 tekens ([Organisatie 71](../eisen/organisatie.md#71)).", "giv": {"ontbreekt": True}}]},
    {"id": "gemeente", "naam": "Gemeente", "soort": "specialisatie", "van": "organisatie", "keuze": "soort organisatie", "indeling": "disjunct", "volledig": True,
     "definitie": "Organisatie van een gemeente.", "bron": "b", "giv": {"element": "Organisatie met organisatietype", "afwijking": "een specialisatie in plaats van een codelijst"},
     "vastlegging": "organisatietype = Gemeente", "archimate_type": "BusinessActor", "gemma_type": "Gemeente"},
    {"id": "samenwerking", "naam": "Samenwerking", "soort": "specialisatie", "van": "organisatie", "keuze": "soort organisatie", "indeling": "disjunct", "volledig": True, "definitie": "d", "bron": "b"},
    {"id": "aanbieder", "naam": "Aanbieder", "soort": "specialisatie", "van": "organisatie", "keuze": "deelname", "indeling": "overlappend", "definitie": "d", "bron": "b"},
    {"id": "software", "naam": "Software", "soort": "entiteit", "definitie": "d", "bron": "b"},
    {"id": "deelnemer", "naam": "Is deelnemer van", "soort": "relatie", "van": "gemeente", "naar": "samenwerking", "kardinaliteit_van": "1", "kardinaliteit_naar": "0..*",
     "terugnaam": "Heeft als deelnemer", "definitie": "d", "bron": "b"},
    {"id": "eigenaar", "naam": "Is eigenaar van", "soort": "relatie", "van": "aanbieder", "naar": "software", "kardinaliteit_van": "1", "kardinaliteit_naar": "0..*", "definitie": "d", "bron": "b",
     "giv": {"element": "Leveranciersorganisatie heeft Voorzieningaanbod"}},
    {"id": "r1", "naam": "Afnemer is gemeente of samenwerking", "soort": "regel", "nummer": "R1", "bij": "organisatie", "definitie": "Een afnemer is een gemeente of een samenwerking.", "bron": "b"},
]}


def test_giv_model_is_geldig_en_rendert_generalisatie_relaties_regels_en_plaatverwijzing(tmp_path):
    model = im.laad(wiki(tmp_path, GIV_MODEL))
    assert im.controleer_model(model) == []
    uit = im.render(model)
    assert "### Gemeente\n\n*Specialisatie.* Organisatie van een gemeente.\n\nSpecialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).\n" in uit
    assert "Specialisatie van Organisatie in de keuze *deelname* (overlappend)." in uit
    assert "| Is deelnemer van | Gemeente (1) is deelnemer van Samenwerking (0..*). Terug: Samenwerking heeft als deelnemer Gemeente. d | b |" in uit
    assert "#### Regels\n\n| Regel | Definitie | Bron |\n|---|---|---|\n| R1: Afnemer is gemeente of samenwerking | Een afnemer is een gemeente of een samenwerking. | b |\n" in uit
    assert "## Organisatie\n\nUitleg.\n\n![Plaat van Organisatie](platen/organisatie.svg)\n" in uit
    assert "![Overzicht van het GIV-Gemeenten](platen/overzicht.svg)\n" in uit


def test_pagina_afbeelding_op_het_giv_toont_elk_element_alfabetisch(tmp_path):
    uit = im.render_giv(im.laad(wiki(tmp_path, GIV_MODEL)))
    assert uit.startswith("---\nid: afbeelding-op-het-giv\ntype: specificaties\nbijgewerkt: 2026-01-01\n---\n") and "Naar het GIV." in uit
    assert "| Element | GIV |\n|---|---|\n| Aanbieder is eigenaar van Software | `Leveranciersorganisatie heeft Voorzieningaanbod` |\n| Gemeente | `Organisatie met organisatietype` — *bewuste afwijking:* een specialisatie in plaats van een codelijst |\n" in uit
    assert "| Organisatie: Korte beschrijving | *ontbreekt in het GIV* |\n| Organisatie: Organisatienaam | `organisatienaam` |\n" in uit


def test_pagina_logische_aanvullingen_met_het_paar_archimate_en_gemma_type_bij_het_element(tmp_path):
    uit = im.render_aanvullingen(im.laad(wiki(tmp_path, GIV_MODEL)))
    assert uit.startswith("---\nid: eisen-aan-het-logisch-model\n")
    assert "## Aanvullingen per element\n\n| Element | Aanvulling |\n|---|---|\n| Gemeente | ArchiMate-type `BusinessActor`, GEMMA type *Gemeente*. organisatietype = Gemeente |\n| Organisatie: Korte beschrijving | Platte tekst" in uit
    assert "Soorten uit de referentiearchitectuur" not in uit
    leeg = im.render_aanvullingen(im.laad(wiki(tmp_path / "leeg")))
    assert "##" not in leeg and "Wat het model niet zegt." in leeg


def test_plaat_toont_vakken_generalisaties_relaties_en_regels(tmp_path):
    dot = im.plaat_dot(im.laad(wiki(tmp_path, GIV_MODEL)), "organisatie")
    assert '"g1" -> "gemeente" [arrowhead=none];' in dot and '"organisatie" -> "g1" [dir=back, arrowtail=empty];' in dot and '"g0" -> "aanbieder"' in dot
    assert "soort organisatie\\n{disjunct en volledig}" in dot and "deelname\\n{overlappend}" in dot
    assert '"gemeente" -> "samenwerking" [label="Is deelnemer van / Heeft als deelnemer", taillabel="1", headlabel="0..*"' in dot
    assert "<TD ALIGN=\"LEFT\">Organisatienaam</TD>" in dot
    org, rest = GIV_MODEL["begrippen"][0], GIV_MODEL["begrippen"][1:]
    model = im.Model(PAGINA, [({"kop": "Basis", "bestand": "basis"}, {"begrippen": [org]}), ({"kop": "Organisatie", "bestand": "organisatie"}, {"begrippen": rest})])
    buiten = im.plaat_dot(model, "organisatie")  # een uiteinde uit een ander domein staat erbij, zonder attributen
    assert "Organisatienaam" not in buiten and '"organisatie" [label=' in buiten
    assert '"r1" [shape=note, style="", label="R1: Afnemer is gemeente of samenwerking\\l"];' in dot and '"r1" -> "organisatie" [style=dashed' in dot


def test_overzichtsplaat_heeft_geen_attributen_en_een_domein_zonder_structuur_geen_plaat(tmp_path):
    model = im.laad(wiki(tmp_path, GIV_MODEL))
    overzicht = im.plaat_dot(model, im.OVERZICHT)
    assert "Organisatienaam" not in overzicht and "R1" not in overzicht
    # Alles in één domein: geen specialisatie met een relatie naar een ander domein, dus alleen Organisatie zonder samenhang valt weg.
    assert '"gemeente"' not in overzicht and '"aanbieder"' not in overzicht and '"software"' not in overzicht
    software, rest = GIV_MODEL["begrippen"][4], [b for i, b in enumerate(GIV_MODEL["begrippen"]) if i != 4]
    twee = im.Model(PAGINA, [({"kop": "Organisatie", "bestand": "organisatie"}, {"begrippen": rest}), ({"kop": "Aanbod", "bestand": "aanbod"}, {"begrippen": [software]})])
    overzicht = im.plaat_dot(twee, im.OVERZICHT)
    # het overzicht noemt alleen de naam van de relatie; de indeling doet Graphviz
    assert '"aanbieder" -> "software" [label="Is eigenaar van", taillabel="1", headlabel="0..*", arrowhead=vee];' in overzicht
    assert '"g0" -> "aanbieder"' in overzicht and "deelname" in overzicht
    assert '"gemeente"' not in overzicht and "soort organisatie" not in overzicht and "Is deelnemer van" not in overzicht
    assert im.plaat_dot(im.laad(wiki(tmp_path / "leeg")), "organisatie") is None
    assert im.plaat_dot(im.laad(wiki(tmp_path / "leeg2")), im.OVERZICHT) is None


def test_uitvoer_schrijft_en_controleert_de_paginas_en_platen_en_ruimt_een_oude_plaat_op(tmp_path):
    root = wiki(tmp_path, GIV_MODEL)
    model = im.laad(root)
    bestanden = im.uitvoer(model, svg=lambda dot: "<svg/>")
    assert set(bestanden) == {im.PAGINA, im.GIV_PAGINA, im.AANVULLINGEN, im.UX_TEKSTEN, f"{im.PLATEN_DIR}/organisatie.svg", f"{im.PLATEN_DIR}/overzicht.svg"}
    assert len(im.verschillen(root, bestanden)) == 6
    im.schrijf(root, bestanden)
    assert im.verschillen(root, bestanden) == []
    (root / im.PLATEN_DIR / "oud.svg").write_text("<svg/>")
    assert im.verschillen(root, bestanden) == [f"{im.PLATEN_DIR}/oud.svg hoort niet bij de YAML; draai render."]
    im.schrijf(root, bestanden)
    assert not (root / im.PLATEN_DIR / "oud.svg").exists()


@pytest.mark.skipif(not shutil.which("dot"), reason="Graphviz ontbreekt")
def test_dot_naar_svg_geeft_een_svg_zonder_versiecommentaar(tmp_path):
    svg = im.dot_naar_svg(im.plaat_dot(im.laad(wiki(tmp_path, GIV_MODEL)), "organisatie"))
    assert svg.lstrip().startswith(("<?xml", "<svg")) and "<!--" not in svg and "Organisatie" in svg


def test_structuurfouten_van_het_giv_model(tmp_path):
    aantal = iter(range(100))

    def fouten(*extra, **vervang):
        begrippen = [dict(b, **vervang.get(b["id"], {})) for b in GIV_MODEL["begrippen"]] + list(extra)
        return "\n".join(im.controleer_model(im.laad(wiki(tmp_path / str(next(aantal)), {"begrippen": begrippen}))))

    assert "'van' (bestaat-niet) is geen entiteit of specialisatie" in fouten(gemeente={"van": "bestaat-niet"})
    assert "veld keuze ontbreekt" in fouten(gemeente={"keuze": ""})
    assert "indeling is disjunct of overlappend" in fouten(gemeente={"indeling": "ongeveer"})
    assert "wijkt af van de andere specialisaties" in fouten(samenwerking={"volledig": False})
    assert "veld naar ontbreekt" in "\n".join(im.controleer_model(im.laad(wiki(tmp_path / "zonder-naar", {"begrippen": [{k: v for k, v in b.items() if k != "naar"} for b in GIV_MODEL["begrippen"]]}))))
    assert "onbekende kardinaliteit_naar" in fouten(eigenaar={"kardinaliteit_naar": "veel"})
    assert "'naar' (r1) is geen entiteit of specialisatie" in fouten(eigenaar={"naar": "r1"})
    assert "veld kardinaliteit_van hoort bij een relatie" in fouten(software={"kardinaliteit_van": "1"})
    assert "terugnaam hoort bij een relatie met uiteinden" in fouten({"id": "z", "naam": "Z", "soort": "relatie", "terugnaam": "x", "definitie": "d", "bron": "b"})
    assert "nummer R1 komt twee keer voor" in fouten({"id": "r2", "naam": "R2", "soort": "regel", "nummer": "R1", "bij": "organisatie", "definitie": "d", "bron": "b"})
    assert "'bij' (software2) is geen entiteit of specialisatie" in fouten(r1={"bij": "software2"})
    assert "veld nummer ontbreekt" in fouten(r1={"nummer": ""})
    assert "nummer is R met een getal, niet 'Regel 1'" in fouten(r1={"nummer": "Regel 1"})
    assert "veld nummer hoort bij een regel" in fouten(software={"nummer": "R9"})
    assert "archimate_type en gemma_type horen samen" in fouten(software={"archimate_type": "Node"})
    assert "veld keuze hoort bij een specialisatie met 'van'" in fouten(software={"keuze": "x"})
    assert "giv is een tabel" in fouten(gemeente={"giv": "organisatienaam"})
    assert "giv.afwijking is leeg" in fouten(gemeente={"giv": {"afwijking": " "}})
    assert "giv.ontbreekt is true en staat alleen" in fouten(gemeente={"giv": {"ontbreekt": True, "element": "x"}})
    assert "vastlegging is leeg" in fouten(gemeente={"vastlegging": ""})


def test_platen_kleuren_per_domein_met_legenda_en_een_onbekend_functiegebied_is_een_fout(tmp_path):
    org, rest = GIV_MODEL["begrippen"][0], GIV_MODEL["begrippen"][1:]
    koppen = [{"kop": "Basis", "bestand": "basis", "functiegebied": "Organisatie"}, {"kop": "Aanbod", "bestand": "organisatie", "functiegebied": "Aanbod"}]
    dot = im.plaat_dot(im.Model(PAGINA, [(koppen[0], {"begrippen": [org]}), (koppen[1], {"begrippen": rest})]), "organisatie")
    vulling, rand = im.KLEUREN["Organisatie"]
    assert f'"organisatie" [label=<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="2"><TR><TD><B>Organisatie</B></TD></TR></TABLE>>, fillcolor="{vulling}", color="{rand}"];' in dot
    assert '"legenda"' in dot and ">Basis</TD>" in dot and ">Aanbod</TD>" in dot
    assert '"legenda"' not in im.plaat_dot(im.Model(PAGINA, [(koppen[1], {"begrippen": GIV_MODEL["begrippen"]})]), "organisatie")  # één domein: geen legenda
    fout = im.Model(PAGINA, [({"kop": "X", "bestand": "x", "functiegebied": "Onbekend"}, {"begrippen": []})])
    assert im.controleer_model(fout) == ["sectie X: onbekend functiegebied 'Onbekend'; kies uit KLEUREN in bpmn_svg.py"]


def test_een_sectie_met_pagina_aanvullingen_staat_alleen_op_de_pagina_logische_aanvullingen(tmp_path):
    techniek = {"tekst": ["Alleen vastlegging."], "attributen": [{"id": "m", "naam": "Mutatiedatum", "definitie": "d.", "type": "datum", "kardinaliteit": "1", "bron": "b"}]}
    model = im.Model(PAGINA, [({"kop": "Organisatie", "bestand": "organisatie"}, ORGANISATIE), ({"kop": "Technische gegevens", "bestand": "t", "pagina": "aanvullingen"}, techniek)])
    assert im.controleer_model(model) == []
    assert "Technische gegevens" not in im.render(model) and "Mutatiedatum" not in im.render(model)
    assert "## Technische gegevens\n\nAlleen vastlegging.\n\n| Attribuut |" in im.render_aanvullingen(model) and "| Mutatiedatum | d. | datum, 1 | b |" in im.render_aanvullingen(model)
    fout = im.Model(PAGINA, [({"kop": "T", "bestand": "t", "pagina": "elders"}, techniek)])
    assert "sectie T: pagina is 'aanvullingen' of ontbreekt, niet 'elders'" in im.controleer_model(fout)


def test_overzicht_toont_een_keuze_helemaal_en_relaties_tussen_getoonde_objecten(tmp_path):
    def obj(i, n, **x):
        return {"id": i, "naam": n, "soort": "entiteit", "definitie": "d", "bron": "b", **x}
    def spec(i, n):
        return {"id": i, "naam": n, "soort": "specialisatie", "van": "koppeling", "keuze": "soort koppeling", "indeling": "disjunct", "definitie": "d", "bron": "b"}
    def relatie(i, van, naar):
        return {"id": i, "naam": i.capitalize(), "soort": "relatie", "van": van, "naar": naar, "kardinaliteit_van": "1", "kardinaliteit_naar": "0..*", "definitie": "d", "bron": "b"}
    model = im.Model(PAGINA, [({"kop": "Aanbod", "bestand": "aanbod"}, {"begrippen": [obj("software", "Software"), obj("compliancy", "Compliancy"), obj("koppeling", "Koppeling"), spec("intern", "Interne koppeling"), spec("extern", "Externe koppeling"),
                                                                                       relatie("heeft", "software", "compliancy"), relatie("extern-met", "extern", "bgv")]}),
                              ({"kop": "Referentiearchitectuur", "bestand": "ra"}, {"begrippen": [obj("bgv", "Buitengemeentelijke voorziening")]})])
    overzicht = im.plaat_dot(model, im.OVERZICHT)
    assert '"software" -> "compliancy"' in overzicht and '-> "intern"' in overzicht and '"extern" -> "bgv"' in overzicht


def test_relatie_met_attributen_is_op_de_plaat_een_relatieklasse(tmp_path):
    org = {"begrippen": [
        {"id": "account", "naam": "Account", "soort": "entiteit", "definitie": "d", "bron": "b"},
        {"id": "organisatie", "naam": "Organisatie", "soort": "entiteit", "definitie": "d", "bron": "b"},
        {"id": "koppeling", "naam": "Is gekoppeld aan", "soort": "relatie", "van": "account", "naar": "organisatie", "kardinaliteit_van": "0..*", "kardinaliteit_naar": "1..*", "relatieklasse": "Accountkoppeling",
         "definitie": "d", "bron": "b", "attributen": [{"id": "rol", "naam": "Gebruikersrol", "definitie": "d", "type": "tekst", "kardinaliteit": "1..*", "bron": "b"}]},
    ]}
    model = im.laad(wiki(tmp_path, org))
    assert im.controleer_model(model) == []
    dot = im.plaat_dot(model, "organisatie")
    assert '"account" -> "koppeling--punt"' in dot and '"koppeling--punt" -> "organisatie"' in dot and '"koppeling" -> "koppeling--punt" [style=dashed' in dot
    assert "<B>Accountkoppeling</B>" in dot and "Gebruikersrol" in dot
    assert "#### Attributen van Accountkoppeling" in im.render(model)
    org["begrippen"][2].pop("attributen")
    assert "Is gekoppeld aan: relatieklasse is de id van een entiteit (zonder attributen bij de relatie), of een naam bij een relatie met attributen" in im.controleer_model(im.laad(wiki(tmp_path / "x", org)))


def test_een_entiteit_als_relatieklasse_hangt_aan_een_relatie_met_zichzelf(tmp_path):
    org = {"begrippen": [
        {"id": "applicatie", "naam": "Applicatie", "soort": "entiteit", "definitie": "d", "bron": "b"},
        {"id": "koppeling", "naam": "Koppeling", "soort": "entiteit", "definitie": "d", "bron": "b", "attributen": [{"id": "richting", "naam": "Richting", "definitie": "d", "type": "tekst", "kardinaliteit": "1", "bron": "b"}]},
        {"id": "intern", "naam": "Heeft interne koppeling met", "soort": "relatie", "van": "applicatie", "naar": "applicatie", "kardinaliteit_van": "0..*", "kardinaliteit_naar": "0..*", "relatieklasse": "koppeling", "definitie": "d", "bron": "b"},
    ]}
    model = im.laad(wiki(tmp_path, org))
    assert im.controleer_model(model) == []
    dot = im.plaat_dot(model, "organisatie")
    assert '"applicatie" -> "intern--punt"' in dot and '"intern--punt" -> "applicatie"' in dot and '"koppeling" -> "intern--punt" [style=dashed' in dot
    assert dot.count("<B>Koppeling</B>") == 1  # het vak van de entiteit, geen tweede vak voor de relatie
    assert "Applicatie (0..*) heeft interne koppeling met Applicatie (0..*). Relatieklasse: Koppeling. d" in im.render(model)
    org["begrippen"][2]["attributen"] = org["begrippen"][1]["attributen"]
    assert "Heeft interne koppeling met: een entiteit als relatieklasse hoort bij een relatie met uiteinden en zonder eigen attributen" in im.controleer_model(im.laad(wiki(tmp_path / "x", org)))


def test_wijzigingen_staan_als_tabel_aan_het_eind(tmp_path):
    pagina = {**PAGINA, "wijzigingen": {"tekst": ["Inzicht."], "rijen": [{"datum": "2026-12-11", "wijziging": "w", "reden": "r"}]}}
    model = im.Model(pagina, im.laad(wiki(tmp_path)).secties)
    assert im.render(model).endswith("## Wijzigingen\n\nInzicht.\n\n| Datum | Wijziging | Reden |\n|---|---|---|\n| 2026-12-11 | w | r |\n")


def test_praatplaat_toont_de_selectie_zonder_kardinaliteiten_en_schuift_een_relatie_door_naar_de_generalisatie(tmp_path):
    model = im.laad(wiki(tmp_path, GIV_MODEL))
    pagina = {**PAGINA, "praatplaat": {"objecten": ["organisatie"], "relaties": ["eigenaar", "onbekend"]}, "overzicht_tekst": ["Alles."]}
    model = im.Model(pagina, model.secties)
    assert im.controleer_model(model) == ["praatplaat: relatie eigenaar heeft uiteinde software zonder getoond object", "praatplaat: onbekend is geen relatie met uiteinden"]
    model.pagina["praatplaat"] = {"objecten": ["organisatie", "aanbieder", "software"], "relaties": ["eigenaar"]}
    assert im.controleer_model(model) == []
    dot = im.plaat_dot(model, im.PRAATPLAAT)
    assert '"aanbieder" -> "software" [label="Is eigenaar van", arrowhead=vee];' in dot and "headlabel" not in dot and '"gemeente"' not in dot
    uit = im.render(model)
    assert "![Praatplaat van het GIV-Gemeenten](platen/praatplaat.svg)" in uit
    assert "## Overzicht van alle domeinen\n\nAlles.\n\n![Overzicht van het GIV-Gemeenten](platen/overzicht.svg)" in uit
    model.pagina["praatplaat"] = {"objecten": ["organisatie", "software"], "relaties": ["eigenaar"]}
    assert '"organisatie" -> "software" [label="Is eigenaar van"' in im.plaat_dot(model, im.PRAATPLAAT)  # Aanbieder niet getoond: de relatie schuift door naar Organisatie


def test_de_eis_uit_het_pve_staat_als_laatste_sectie(tmp_path):
    pagina = {**PAGINA, "eis": {"kop": "Eis uit het PvE", "tekst": "### 93 Gebaseerd op\n\nTekst.\n"}}
    model = im.Model(pagina, im.laad(wiki(tmp_path)).secties)
    assert im.render(model).endswith("## Eis uit het PvE\n\n### 93 Gebaseerd op\n\nTekst.\n")


def test_regels_staan_op_volgorde_van_hun_getal(tmp_path):
    regels = [{"id": f"r{n}", "naam": f"Regel {n}", "soort": "regel", "nummer": f"R{n}", "bij": "organisatie", "definitie": "d", "bron": "b"} for n in (10, 2)]
    model = im.laad(wiki(tmp_path, {**ORGANISATIE, "begrippen": ORGANISATIE["begrippen"] + regels}))
    uit = im.render(model)
    assert uit.index("R2: Regel 2") < uit.index("R10: Regel 10")


UI_ORGANISATIE = {"begrippen": [
    {"id": "organisatie", "naam": "Organisatie", "soort": "entiteit", "definitie": "d", "bron": "b", "attributen": [
        {"id": "naam", "naam": "Organisatienaam", "definitie": "d", "type": "tekst", "kardinaliteit": "1", "bron": "b", "ui": {"label": "Naam van de organisatie", "toelichting": "Zoals de organisatie zich noemt."}},
        {"id": "sort", "naam": "Soort", "definitie": "d", "type": "waardenlijst", "waardenlijst": "soort", "kardinaliteit": "0..*", "bron": "b"},
    ]},
    {"id": "sector", "naam": "Sector", "soort": "entiteit", "definitie": "d", "bron": "b"},
    {"id": "behoort", "naam": "Behoort tot", "soort": "relatie", "van": "organisatie", "naar": "sector", "kardinaliteit_van": "0..*", "kardinaliteit_naar": "1", "terugnaam": "Omvat", "definitie": "d", "bron": "b",
     "ui": {"label": "Sector", "terug_label": "Organisaties", "toelichting": "Kies er één.", "uitleg": "De sector waarin de organisatie werkt."},
     "attributen": [{"id": "sinds", "naam": "Sinds", "definitie": "d", "type": "datum", "kardinaliteit": "1", "bron": "b"}]},
    {"id": "soort", "naam": "Soort", "soort": "waardenlijst", "beheer": "vast", "definitie": "d", "bron": "b"},
    {"id": "gemeente", "naam": "Gemeente", "soort": "waarde", "van": "soort", "definitie": "d", "bron": "b", "ui": {"uitleg": "Een gemeente."}},
]}


def test_ux_teksten_tonen_per_object_de_velden_met_label_toelichting_en_uitleg(tmp_path):
    model = im.laad(wiki(tmp_path, UI_ORGANISATIE))
    assert im.controleer_model(model) == []
    uit = im.render_ux(model)
    assert "### Organisatie\n\n| Veld | Invoer | Tekst |\n|---|---|---|\n" in uit
    assert "| Naam van de organisatie *(model: Organisatienaam)* | tekst | Zoals de organisatie zich noemt. |\n" in uit
    assert "| Soort (niet verplicht) | keuze uit Soort (meer dan één) | *Uitleg per waarde:* [Soort](#soort) |\n" in uit
    assert "| Sector *(model: Behoort tot)* | keuze uit Sector | Kies er één. *Uitleg:* De sector waarin de organisatie werkt. |\n" in uit
    assert "### Sector\n" in uit and "| Organisaties (niet verplicht) *(model: Omvat)* | keuze uit Organisatie (meer dan één) | *Uitleg:* De sector waarin de organisatie werkt. |\n" in uit
    assert "## Waarden\n\n### Soort\n\n| Waarde | Aanvullende uitleg |\n|---|---|\n| Gemeente | Een gemeente. |\n" in uit
    assert "| Sector: Sinds *(model: Behoort tot: Sinds)* | datum |" in uit  # het label van de relatie telt ook als het attribuut er geen heeft
    assert "Zoals de organisatie zich noemt." not in im.render(model)


def test_een_verborgen_relatie_is_geen_veld(tmp_path):
    org = {"begrippen": [dict(b, ui={"verborgen": True}) if b["id"] == "behoort" else b for b in UI_ORGANISATIE["begrippen"]]}
    model = im.laad(wiki(tmp_path, org))
    assert im.controleer_model(model) == []
    uit = im.render_ux(model)
    assert "Behoort tot" not in uit and "Omvat" not in uit
    org["begrippen"] = [dict(b, ui={"verborgen": True, "label": "X"}) if b["id"] == "behoort" else b for b in org["begrippen"]]
    assert "ui.verborgen is true, zonder andere teksten" in "\n".join(im.controleer_model(im.laad(wiki(tmp_path / "x", org))))


def test_ui_fouten(tmp_path):
    slecht = {"begrippen": [
        {"id": "o", "naam": "Organisatie", "soort": "entiteit", "definitie": "d", "bron": "b", "ui": {"label": "Organisatie", "kleur": "rood"}, "attributen": [
            {"id": "n", "naam": "Naam", "definitie": "d", "type": "tekst", "kardinaliteit": "1", "bron": "b", "ui": {"label": "Naam:", "toelichting": "Zie [hier](x.md).", "terug_label": "Terug"}},
            {"id": "m", "naam": "Motto", "definitie": "d", "type": "tekst", "kardinaliteit": "1", "bron": "b", "ui": {"uitleg": "regel een\nregel twee"}},
        ]},
        {"id": "w", "naam": "W", "soort": "waarde", "van": "o", "definitie": "d", "bron": "b", "ui": {"label": "Waarde"}},
        {"id": "r1", "naam": "R1", "soort": "regel", "nummer": "R1", "bij": "o", "definitie": "d", "bron": "b", "ui": {"label": "Regel"}},
    ]}
    fouten = "\n".join(im.controleer_model(im.laad(wiki(tmp_path, slecht))))
    assert "Organisatie: ui is een tabel met" in fouten
    assert "ui.label eindigt op een dubbele punt" in fouten and "ui.toelichting bevat geen link" in fouten and "ui.terug_label hoort bij een relatie" in fouten
    assert "ui.uitleg is tekst op één regel" in fouten and "een regel heeft geen ui" in fouten and "een waarde heeft geen ui.label" in fouten
    gelijk = {"begrippen": [{"id": "o", "naam": "Organisatie", "soort": "entiteit", "definitie": "d", "bron": "b", "ui": {"label": "Organisatie"}}]}
    assert "ui.label is gelijk aan de naam" in "\n".join(im.controleer_model(im.laad(wiki(tmp_path / "x", gelijk))))


def test_een_keuze_tussen_specialisaties_is_een_veld_met_eigen_teksten(tmp_path):
    org = {"begrippen": [
        {"id": "o", "naam": "Organisatie", "soort": "entiteit", "definitie": "d", "bron": "b", "ui": {"keuzes": {"soort organisatie": {"label": "Wat voor organisatie is het", "toelichting": "Kies er één."}}}},
        {"id": "g", "naam": "Gemeente", "soort": "specialisatie", "van": "o", "keuze": "soort organisatie", "indeling": "disjunct", "volledig": True, "definitie": "d", "bron": "b"},
        {"id": "l", "naam": "Leverancier", "soort": "specialisatie", "van": "o", "keuze": "soort organisatie", "indeling": "disjunct", "volledig": True, "definitie": "d", "bron": "b", "ui": {"uitleg": "Een bedrijf."}},
        {"id": "a", "naam": "Aanbieder", "soort": "specialisatie", "van": "o", "keuze": "deelname", "indeling": "overlappend", "definitie": "d", "bron": "b"},
    ]}
    model = im.laad(wiki(tmp_path, org))
    assert im.controleer_model(model) == []
    uit = im.render_ux(model)
    assert "| Wat voor organisatie is het *(model: Soort organisatie)* | keuze uit Gemeente, Leverancier | Kies er één. *Uitleg:* <br>*Leverancier:* Een bedrijf. |\n| Deelname (niet verplicht) | keuze uit Aanbieder (meer dan één) | |\n" in uit
    assert "### Leverancier\n\nEen bedrijf.\n" not in uit  # een specialisatie zonder velden krijgt geen eigen blok
    org["begrippen"][0]["ui"] = {"keuzes": {"deelname": {"uitleg": "Mag leeg.", "verplicht": True}}}
    model = im.laad(wiki(tmp_path / "v", org))
    assert im.controleer_model(model) == [] and "| Deelname | keuze uit Aanbieder (meer dan één) | *Uitleg:* Mag leeg. |" in im.render_ux(model)
    org["begrippen"][0]["ui"] = {"keuzes": {"bestaat niet": {"label": "X"}, "deelname": {"terug_label": "Y"}}}
    fouten = "\n".join(im.controleer_model(im.laad(wiki(tmp_path / "x", org))))
    assert "noemt 'bestaat niet'" in fouten and "ui.keuzes.deelname is een tabel met" in fouten


def test_een_veld_dat_alleen_in_een_geval_verplicht_is_noemt_de_voorwaarde(tmp_path):
    def met(kardinaliteit, naar):
        return {"begrippen": [
            {"id": "o", "naam": "Organisatie", "soort": "entiteit", "definitie": "d", "bron": "b", "attributen": [
                {"id": "l", "naam": "Licentie", "definitie": "d", "type": "tekst", "kardinaliteit": kardinaliteit, "bron": "b", "ui": {"verplicht": "bij open source"}}]},
            {"id": "s", "naam": "Sector", "soort": "entiteit", "definitie": "d", "bron": "b"},
            {"id": "r", "naam": "Behoort tot", "soort": "relatie", "van": "o", "naar": "s", "kardinaliteit_van": "0..*", "kardinaliteit_naar": naar, "terugnaam": "Omvat", "definitie": "d", "bron": "b", "ui": {"label": "Sector", "verplicht": "bij een gemeente"}},
        ]}
    model = im.laad(wiki(tmp_path, met("0..1", "0..1")))
    assert im.controleer_model(model) == []
    uit = im.render_ux(model)
    assert "| Licentie (verplicht bij open source) | tekst | |\n" in uit
    assert "| Sector (verplicht bij een gemeente) *(model: Behoort tot)* |" in uit
    assert "| Omvat (niet verplicht) |" in uit  # de voorwaarde geldt niet voor de terugrichting
    fouten = im.controleer_model(im.laad(wiki(tmp_path / "x", met("1", "1..*"))))
    assert len([f for f in fouten if "ui.verplicht hoort bij" in f]) == 2


def test_een_keuze_samen_met_een_waardenlijst_is_een_veld(tmp_path):
    def met(samen_met):
        return {"begrippen": [
            {"id": "d", "naam": "Dienst", "soort": "entiteit", "definitie": "d", "bron": "b", "ui": {"keuzes": {"soort dienst": {"samen_met": samen_met, "verplicht": True}}}, "attributen": [
                {"id": "dt", "naam": "Diensttype", "definitie": "d", "type": "waardenlijst", "waardenlijst": "w", "kardinaliteit": "0..1", "bron": "b"}]},
            {"id": "h", "naam": "Hostingdienst", "soort": "specialisatie", "van": "d", "keuze": "soort dienst", "indeling": "disjunct", "definitie": "d", "bron": "b"},
            {"id": "w", "naam": "Diensttype", "soort": "waardenlijst", "beheer": "vast", "definitie": "d", "bron": "b"},
            {"id": "a", "naam": "Advies", "soort": "waarde", "van": "w", "definitie": "d", "bron": "b", "ui": {"uitleg": "Raad."}},
        ]}
    model = im.laad(wiki(tmp_path, met("dt")))
    assert im.controleer_model(model) == []
    uit = im.render_ux(model)
    assert "| Soort dienst *(model: Soort dienst en Diensttype)* | keuze uit Diensttype, Hostingdienst | *Uitleg per waarde:* [Diensttype](#diensttype) |\n" in uit
    assert "\n| Diensttype" not in uit  # geen eigen veld meer
    assert "samen_met noemt 'x'" in "\n".join(im.controleer_model(im.laad(wiki(tmp_path / "x", met("x")))))
