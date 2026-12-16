"""De pakketten van eisen waarvoor de acceptatiecriteria worden ingedikt (plan 2026-12-16, Pakketten).

Deze indeling staat alleen hier; `nummeren.py`, `dossier.py` en de skill `softwarecatalogus-criteria-indikken` gebruiken haar.
"""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Pakket:
    naam: str
    pve: frozenset[int]

    def bevat(self, eis_id: str) -> bool:
        """Hoort de eis bij dit pakket? 12a hoort bij PvE 12."""
        nummer = re.match(r"\d+", eis_id)
        return bool(nummer) and int(nummer.group()) in self.pve


def _nrs(*reeksen: tuple[int, int]) -> frozenset[int]:
    return frozenset(n for van, tot in reeksen for n in range(van, tot + 1))


PAKKETTEN = {
    "organisatie": Pakket("Organisatie", _nrs((63, 71))),
    "toegangsbeveiliging": Pakket("Toegangsbeveiliging", _nrs((78, 85))),
    "aanbod-vastleggen": Pakket("Aanbod vastleggen", _nrs((2, 10), (14, 18))),
    "aanbod-vinden": Pakket("Aanbod vinden en in bulk bijwerken", _nrs((1, 1), (11, 13), (19, 21))),
    "gebruik": Pakket("Gebruik", _nrs((31, 46))),
    "referentiearchitectuur": Pakket("Referentiearchitectuur", _nrs((72, 77))),
    "content-en-api": Pakket("Content en configuratie, API", _nrs((22, 27), (86, 86), (104, 107))),
}
