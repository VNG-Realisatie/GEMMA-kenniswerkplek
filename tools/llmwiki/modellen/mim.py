"""Een informatiemodel in de XML-serialisatie van MIM 1.1 (Metamodel Informatie Modellering), zoals Enterprise Architect
die exporteert.

Het resultaat is het JSON-formaat van `sources/modellen/` voor een MIM-model (zie FORMAAT.md): `model`, `elementen`
en `relaties`.
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

NS = "http://www.geostandaarden.nl/mim/informatiemodel/v1"
ROOT_TAG = f"{{{NS}}}Informatiemodel"
XLINK_HREF = "{http://www.w3.org/1999/xlink}href"
TEKSTVELDEN = ("definitie", "toelichting")


def _naam(el) -> str:
    return el.tag.split("}")[-1]


def _tekst(el) -> str:
    """De tekst van een veld met XHTML-inhoud (`definitie`, `toelichting`): alinea's gescheiden door een lege regel."""
    alineas = [re.sub(r"\s+", " ", "".join(p.itertext())).strip() for p in el.iter() if _naam(p) == "p"]
    if not alineas:
        alineas = [re.sub(r"\s+", " ", "".join(el.itertext())).strip()]
    return "\n\n".join(a for a in alineas if a)


def _verwijzing(el) -> dict | None:
    """`{id, naam}` als het veld één verwijzing (`…Ref` met xlink:href) bevat, anders None."""
    refs = [k for k in el.iter() if _naam(k).endswith("Ref") and k.get(XLINK_HREF)]
    if len(refs) != 1:
        return None
    return {"id": refs[0].get(XLINK_HREF).lstrip("#"), "naam": (refs[0].text or "").strip()}


def _construct(el) -> dict:
    """Een MIM-construct als dict: lege velden vallen weg, een lijst van constructen blijft een lijst."""
    uit: dict = {"mim_type": _naam(el)}
    if el.get("id"):
        uit["id"] = el.get("id")
    for kind in el:
        veld = _naam(kind)
        if veld in TEKSTVELDEN:
            tekst = _tekst(kind)
            if tekst:
                uit[veld] = tekst
        elif veld == "kenmerken":
            uit[veld] = {k.get("naam", ""): (k.text or "").strip() for k in kind}
        elif len(kind) == 0:
            tekst = (kind.text or "").strip()
            if tekst:
                uit[veld] = tekst
        elif (ref := _verwijzing(kind)) is not None and all(_naam(k).endswith("Ref") for k in kind):
            uit[veld] = ref
        else:
            uit[veld] = [_construct(k) for k in kind]
    return uit


def parse_mim(pad: Path) -> dict:
    root = ET.parse(pad).getroot()
    model = {_naam(k): (k.text or "").strip() for k in root if len(k) == 0 and (k.text or "").strip()}
    kenmerken = next((k for k in root if _naam(k) == "kenmerken"), None)
    if kenmerken is not None:
        model["kenmerken"] = {k.get("naam", ""): (k.text or "").strip() for k in kenmerken}
    elementen, relaties = {}, {}
    packages = next((k for k in root if _naam(k) == "packages"), [])
    for package in packages:
        pakket = (package.findtext(f"{{{NS}}}naam") or "").strip()
        for groep in package:
            if len(groep) == 0:
                continue
            for el in groep:
                if not el.get("id"):
                    continue
                e = _construct(el)
                e["package"] = pakket
                e["package_soort"] = _naam(package)
                for i, rel in enumerate(e.pop("relatiesoorten", []), start=1):
                    rel_id = f"{e['id']}/relatiesoort-{i}"
                    rel.update({"id": rel_id, "bron": e["id"], "bron_naam": e.get("naam", "")})
                    doel = rel.pop("doel", None)
                    if doel:
                        rel["doel"], rel["doel_naam"] = doel["id"], doel["naam"]
                    relaties[rel_id] = rel
                elementen[e["id"]] = e
    return {"model": model, "elementen": elementen, "relaties": relaties}
