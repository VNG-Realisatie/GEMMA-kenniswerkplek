"""Export van het GIV-Gemeenten naar Archi: zet de YAML in `werkwijze/informatiemodel/` om naar de invoer (JSON) van de skill `archimate-export`.

Afspraken (besluiten van de redacteur, 2026-12-11):
- Entiteiten en specialisaties worden DataObjects, dezelfde objecten als op de platen; waardenlijsten niet (besluit van de redacteur, 2026-12-12, vervangt dat van 2026-12-11); een specialisatie krijgt een Specialization-relatie naar haar generalisatie; elke relatie met uiteinden wordt een relatie tussen die objecten. Een entiteit die de relatieklasse van een relatie is (Koppeling), krijgt een Association naar die relatie (besluit van de redacteur, 2026-12-12). Attributen en waarden staan alleen in de documentatie van hun object.
- Per domein (sectie van pagina.yaml) een Grouping met een Aggregation-relatie naar elk object van het domein. De views maakt de redacteur in Archi zelf op basis van de groupings; de export schrijft er geen.
- Wat al een Archi-id heeft (`archi`) wordt gekoppeld (naam en documentatie komen uit het GIV-Gemeenten, dat leidend is); de rest is nieuw. Een relatie wordt alleen gekoppeld als het Archi-model een relatie met dezelfde uiteinden heeft; anders is zij nieuw, en blijft de oude Archi-relatie ongemoeid.
- Prefix `giv-gemeenten`; de namespace verandert nooit.

Gebruik (het Archi-bestand mag een zip zijn; het model.xml erin wordt gebruikt):
  uv run python wikis/softwarecatalogus/tools/archi_export.py DOEL.archimate -o export.archimate [--invoer invoer.json]
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

_spec = importlib.util.spec_from_file_location("sc_informatiemodel", Path(__file__).with_name("informatiemodel.py"))
informatiemodel = importlib.util.module_from_spec(_spec)
sys.modules["sc_informatiemodel"] = informatiemodel
_spec.loader.exec_module(informatiemodel)

SKILL = Path.home() / ".claude/skills/archimate-export/scripts/archimate_export.py"
PREFIX = "giv-gemeenten"
NAMESPACE = "https://github.com/VNG-Realisatie/second-brain/softwarecatalogus/giv-gemeenten"
XSI = "{http://www.w3.org/2001/XMLSchema-instance}type"
OBJECTSOORTEN = informatiemodel.OBJECTEN  # zoals op de platen
DOMEIN_MAP = "domein"


def tekst_zonder_links(tekst: str) -> str:
    """Archi toont platte tekst: `[tekst](pad)` wordt `tekst`."""
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", tekst).replace("**", "").replace("`", "")


def archi_model(pad: Path) -> ET.Element:
    """De root van model.xml; het .archimate-bestand is een zip als het afbeeldingen bevat."""
    if zipfile.is_zipfile(pad):
        with zipfile.ZipFile(pad) as z:
            return ET.fromstring(z.read("model.xml"))
    return ET.parse(pad).getroot()


def archi_objecten(root: ET.Element) -> dict[str, ET.Element]:
    return {e.get("id"): e for e in root.iter() if e.get("id") and e.tag in ("element", "child") and e.get(XSI)} | {
        e.get("id"): e for e in root.iter("element") if e.get("id")
    }


def archi_ids(b: dict) -> list[str]:
    a = b.get("archi") or []
    return [a] if isinstance(a, str) else list(a)


def documentatie(model, b: dict) -> str:
    if b["soort"] == "relatie":
        return tekst_zonder_links(informatiemodel.relatiedefinitie(model, b))
    tekst = b["definitie"]
    if b["soort"] == "specialisatie" and b.get("van"):
        tekst += f" Is een {model.per_id()[b['van']]['naam']}, naar {b['keuze']}."
    return tekst_zonder_links(tekst)


def bouw(model, doel: dict[str, ET.Element]) -> dict:
    """De invoer van de skill. `doel`: de objecten van het Archi-model dat de export bijwerkt."""
    namen, soorten = model.per_id(), model.soorten()
    domein_van = {i: kop for i, kop in model.domein().items()}
    folders = [
        {"key": DOMEIN_MAP, "name": "GIV-Gemeenten", "parent": "application"},
        {"key": "domeinen", "name": "GIV-Gemeenten", "parent": "other"},
    ]
    elementen, relaties, element_van = [], [], {}  # element_van: id van het GIV-Gemeenten → sleutel
    gekoppeld: dict[str, str] = {}  # id van het GIV-Gemeenten → Archi-id van het DataObject

    for b in model.begrippen():
        if b["soort"] not in OBJECTSOORTEN:
            continue
        eigenschappen = {"id": b["id"], "soort": b["soort"]}
        koppel = next((i for i in archi_ids(b) if i in doel and doel[i].get(XSI) == "archimate:DataObject"), None)
        element = {"key": b["id"], "type": "DataObject", "name": b["naam"], "documentation": documentatie(model, b), "properties": eigenschappen}
        if koppel:
            gekoppeld[b["id"]] = koppel
            element["id"] = koppel
        else:
            element["folder"] = DOMEIN_MAP
        elementen.append(element)
        element_van[b["id"]] = b["id"]

    def archi_relatie(b: dict, soort: str | None, van: str, naar: str) -> str | None:
        """Een bestaande Archi-relatie van dit begrip met dezelfde uiteinden (en bij een soort: hetzelfde type)."""
        if van not in gekoppeld or naar not in gekoppeld:
            return None
        for i in archi_ids(b):
            r = doel.get(i)
            if r is None or not r.get(XSI, "").endswith("Relationship") or (soort and r.get(XSI) != soort):
                continue
            if r.get("source") == gekoppeld[van] and r.get("target") == gekoppeld[naar]:
                return i
        return None

    for b in model.begrippen():
        if b["soort"] == "specialisatie" and b.get("van"):
            r = {"key": f"specialisatie-{b['id']}", "type": "Specialization", "source": b["id"], "target": b["van"], "properties": {"id": b["id"], "soort": "specialisatie"}}
            if gevonden := archi_relatie(b, "archimate:SpecializationRelationship", b["id"], b["van"]):
                r["id"] = gevonden
            relaties.append(r)
        elif b["soort"] == "relatie" and b.get("van"):
            r = {"key": b["id"], "type": "Association", "source": b["van"], "target": b["naar"], "name": b["naam"], "documentation": documentatie(model, b), "properties": {"id": b["id"], "soort": "relatie"}, "directed": True}
            gevonden = archi_relatie(b, None, b["van"], b["naar"])
            if gevonden:
                r = {"key": b["id"], "type": doel[gevonden].get(XSI).removeprefix("archimate:").removesuffix("Relationship"), "source": b["van"], "target": b["naar"], "id": gevonden}
            relaties.append(r)
            if klasse := informatiemodel.relatieklasse_object(b, soorten):
                # relatieklasse (UML): een Association van het object naar de relatie, zoals in het Archi-model
                sleutel = f"relatieklasse-{b['id']}"
                k = {"key": sleutel, "type": "Association", "source": klasse, "target": b["id"], "properties": {"id": b["id"], "soort": "relatieklasse"}}
                if gevonden and klasse in gekoppeld:  # een bestaande Association tussen het object en de gekoppelde relatie, in welke richting ook
                    for i in archi_ids(b):
                        a = doel.get(i)
                        if a is not None and a.get(XSI) == "archimate:AssociationRelationship" and {a.get("source"), a.get("target")} == {gekoppeld[klasse], gevonden}:
                            van_object = a.get("source") == gekoppeld[klasse]
                            k = {"key": sleutel, "type": "Association", "source": klasse if van_object else b["id"], "target": b["id"] if van_object else klasse, "id": i}
                            break
                relaties.append(k)

    for kop, inhoud in model.secties:
        if kop.get("bestand") is None or model.op_aanvullingen(kop):
            continue
        sleutel = f"domein-{kop['bestand']}"
        leden = [b["id"] for b in inhoud.get("begrippen", []) if b["soort"] in OBJECTSOORTEN]
        elementen.append({"key": sleutel, "type": "Grouping", "name": f"GIV-Gemeenten: {kop['kop']}", "folder": "domeinen",
                          "documentation": f"De objecten en specialisaties van het domein {kop['kop']} in het GIV-Gemeenten; bouw hierop de view van het domein.",
                          "properties": {"domein": kop["kop"]}})
        relaties += [{"key": f"{sleutel}-{i}", "type": "Aggregation", "source": sleutel, "target": i} for i in leden]
    return {
        "convention": "1", "prefix": PREFIX, "namespace": NAMESPACE,
        "model": {"name": "GIV-Gemeenten (Softwarecatalogus)", "purpose": f"Het GIV-Gemeenten: {informatiemodel.PAGINA}", "properties": {"bron": "wikis/softwarecatalogus/werkwijze/informatiemodel"}},
        "folders": folders, "elements": elementen, "relations": relaties,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("doel", type=Path, help="actuele kopie van het Archi-model dat wordt bijgewerkt")
    ap.add_argument("-o", "--uit", type=Path, help="het .archimate-bestand dat de skill schrijft")
    ap.add_argument("--invoer", type=Path, help="bewaar de invoer van de skill (JSON)")
    ap.add_argument("--controle", action="store_true", help="alleen de invoer controleren (skill --check)")
    args = ap.parse_args(argv)
    model = informatiemodel.laad()
    fouten = informatiemodel.controleer_model(model)
    if fouten:
        print("\n".join(f"FOUT {f}" for f in fouten))
        return 1
    root = archi_model(args.doel)
    invoer = bouw(model, archi_objecten(root))
    with tempfile.TemporaryDirectory() as tmp:
        pad = args.invoer or Path(tmp) / "invoer.json"
        pad.write_text(json.dumps(invoer, ensure_ascii=False, indent=1), encoding="utf-8")
        doel = Path(tmp) / "doel.archimate"
        doel.write_bytes(ET.tostring(root, encoding="utf-8", xml_declaration=True))
        opdracht = [sys.executable, str(SKILL), str(pad), "--target", str(doel)]
        opdracht += ["--check"] if args.controle or not args.uit else ["-o", str(args.uit)]
        return subprocess.run(opdracht).returncode


if __name__ == "__main__":
    sys.exit(main())
