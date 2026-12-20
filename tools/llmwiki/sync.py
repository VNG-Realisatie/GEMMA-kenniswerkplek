"""Pywikibot-laag voor sync-wiki's. Zie docs/onderbouwing.md 5.10a.

- De servers staan in `wiki.yaml` onder `doelen`; llmwiki maakt daar bij het starten
  een pywikibot-family van in `.work/pywikibot/families/`.
- Inloggegevens komen uit KeePassXC of uit omgevingsvariabelen (`geheimen.py`). Ze gaan
  in het geheugen naar pywikibot; llmwiki schrijft ze nergens weg.
- Pywikibots werkmap (sessiecookie, throttle) is `.work/pywikibot/`, zonder
  user-config.py. Wie zelf PYWIKIBOT_DIR heeft gezet, houdt de eigen configuratie.
"""
from __future__ import annotations

import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

from . import doelen, geheimen

REPO_ROOT = Path(__file__).resolve().parents[2]


class SyncError(RuntimeError):
    pass


class ConflictError(SyncError):
    """Live revisie wijkt af van de bekende basisrevisie."""


def _import_pywikibot():
    if "pywikibot" not in sys.modules and "PYWIKIBOT_DIR" not in os.environ:
        werkmap = REPO_ROOT / ".work" / "pywikibot"
        werkmap.mkdir(parents=True, exist_ok=True)
        # pywikibot gebruikt PYWIKIBOT_DIR alleen als daar een user-config.py staat; anders valt het terug op de
        # huidige map en komen sessiecookie, cache en throttle-bestand daar terecht. Het bestand blijft leeg.
        user_config = werkmap / "user-config.py"
        if not user_config.exists():
            user_config.write_text("# Leeg: llmwiki configureert pywikibot zelf (tools/llmwiki/sync.py).\n",
                                   encoding="utf-8", newline="\n")
        os.environ["PYWIKIBOT_DIR"] = str(werkmap)
        os.environ.setdefault("PYWIKIBOT_NO_USER_CONFIG", "2")
    try:
        import pywikibot
    except ImportError as exc:
        raise SyncError("pywikibot ontbreekt. Draai 'uv sync'.") from exc
    return pywikibot


@dataclass
class PageResult:
    title: str
    text: str
    revid: int
    namespace: int = 0
    contentmodel: str = "wikitext"


def _family_naam(wiki_yaml: dict) -> str:
    return re.sub(r"[^a-z0-9]", "", str(wiki_yaml.get("key", "")).lower()) or "llmwiki"


def _family_tekst(naam: str, wiki_doelen: dict[str, dict]) -> str:
    """Pywikibot-family met elk doel als 'code'; alleen servers en paden."""
    servers = {d: urlsplit(t["server"]) for d, t in wiki_doelen.items()}
    langs = {d: u.netloc for d, u in servers.items()}
    paden = {d: t.get("scriptpath", "") for d, t in wiki_doelen.items()}
    protocollen = {d: u.scheme for d, u in servers.items()}
    return (
        "# Gemaakt door llmwiki uit wiki.yaml (doelen); niet bewerken.\n"
        "from pywikibot import family\n\n\n"
        "class Family(family.Family):\n"
        f"    name = {naam!r}\n"
        f"    langs = {langs!r}\n\n"
        "    def scriptpath(self, code):\n"
        f"        return {paden!r}[code]\n\n"
        "    def protocol(self, code):\n"
        f"        return {protocollen!r}[code]\n"
    )


def _registreer_family(pywikibot, wiki_yaml: dict) -> str:
    naam = _family_naam(wiki_yaml)
    config = getattr(pywikibot, "config", None)
    if config is not None:
        map_ = REPO_ROOT / ".work" / "pywikibot" / "families"
        map_.mkdir(parents=True, exist_ok=True)
        (map_ / f"{naam}_family.py").write_text(
            _family_tekst(naam, doelen.alle(wiki_yaml)), encoding="utf-8", newline="\n"
        )
        config.register_families_folder(str(map_))
    return naam


def get_site(wiki_yaml: dict, doel: str = "site"):
    """Site voor 'site' (hoofddoel) of een andere naam uit `doelen`, ingelogd.

    Met `geheimen_voorvoegsel` komen botgebruiker (`Hoofdaccount@botnaam`), botwachtwoord en bij `http_toegang` de
    Basic-Auth-gegevens uit `geheimen.haal`; zonder dat veld logt pywikibot in volgens de eigen configuratie."""
    naam = doelen.naam_van(wiki_yaml, doel)
    target = doelen.alle(wiki_yaml).get(naam)
    if target is None:
        raise SyncError(f"Onbekend doel '{doel}' (niet in wiki.yaml 'doelen'; controleer ook 'hoofddoel')")
    inlog = None
    if voorvoegsel := wiki_yaml.get("geheimen_voorvoegsel"):
        try:
            inlog = geheimen.haal(voorvoegsel, naam, target["server"], http=bool(target.get("http_toegang")))
        except geheimen.GeheimenError as exc:
            raise SyncError(
                f"Inloggegevens voor doel '{naam}' ontbreken: {exc}. Zie README, 'Inloggen op GEMMA Online'."
            ) from exc
        print(f"Inloggegevens voor doel '{naam}' uit {inlog.bron}.", file=sys.stderr)
    pywikibot = _import_pywikibot()
    family = _registreer_family(pywikibot, wiki_yaml)
    if inlog and inlog.http:
        pywikibot.config.authenticate[urlsplit(target["server"]).netloc] = inlog.http
    hoofdnaam = inlog.bot[0].partition("@")[0] if inlog else None
    try:
        site = pywikibot.Site(naam, family, **({"user": hoofdnaam} if hoofdnaam else {}))
    except Exception as exc:  # o.a. pywikibot.exceptions.UnknownFamilyError
        raise SyncError(f"Site '{family}' (code '{naam}') onbekend: {exc}") from exc
    if inlog:
        # Eerst de sessiecookie van een eerdere login proberen: binnen een botwachtwoord-sessie weigert
        # MediaWiki een nieuwe login ("Cannot log in when using BotPasswordSessionProvider sessions").
        site.login(cookie_only=True)
        if site.logged_in():
            return site
        manager = pywikibot.login.ClientLoginManager(site=site, user=hoofdnaam, password=inlog.bot[1])
        manager.login_name = inlog.bot[0]  # botwachtwoord: 'Hoofdaccount@botnaam'
        if not manager.login():
            raise SyncError(f"Inloggen op doel '{naam}' als '{inlog.bot[0]}' mislukt; controleer de inloggegevens.")
    site.login()
    return site


def _page_result(title: str, page) -> PageResult:
    # page.namespace()/.content_model: exacte pywikibot-attribuutnamen nog te
    # bevestigen tegen een live site (zie plan, open punten); redelijke
    # standaardwaarden als een attribuut ontbreekt (zoals de nep-client in
    # tests, die geen namespace/contentmodel kent).
    try:
        namespace = page.namespace().id
    except Exception:
        namespace = 0
    contentmodel = getattr(page, "content_model", "wikitext")
    return PageResult(title, page.text, page.latest_revision_id, namespace, contentmodel)


def pull_page(site, title: str) -> PageResult:
    pywikibot = _import_pywikibot()
    page = pywikibot.Page(site, title)
    if not page.exists():
        raise SyncError(f"Pagina bestaat niet: {title}")
    return _page_result(title, page)


def pull_pages(site, titles: list[str]) -> dict[str, PageResult]:
    pywikibot = _import_pywikibot()
    pages = {t: pywikibot.Page(site, t) for t in titles}
    list(site.preloadpages(pages.values()))
    return {t: _page_result(t, p) for t, p in pages.items() if p.exists()}


def page_categories(site, title: str) -> list[str]:
    """Categorienamen van een pagina, zonder 'Categorie:'/'Category:'-prefix."""
    pywikibot = _import_pywikibot()
    page = pywikibot.Page(site, title)
    return [c.title(with_ns=False) for c in page.categories()]


def subpage_titles(site, title: str) -> list[str]:
    """Alle subpagina's van `title`, op elke diepte, ongeacht hun eigen status
    of categorie -- pagina/subpagina is een harde link, altijd meenemen."""
    pywikibot = _import_pywikibot()
    page = pywikibot.Page(site, title)
    bare, ns_id = page.title(with_ns=False), page.namespace().id
    return [p.title() for p in site.allpages(prefix=bare + "/", namespace=ns_id)]


@dataclass
class CategoryTreeEntry:
    categorie_pad: list[str]
    titel: str
    namespace: int


def category_tree(site, root_categorie: str):
    """Wandelt een categorie en al haar subcategorieën recursief af (cykelveilig
    via een bezocht-set). Yield één CategoryTreeEntry per artikel-lid, met
    `categorie_pad` = de categorienamen van root tot en met de directe
    oudercategorie van dat lid (zonder 'Categorie:'-prefix). Categoriepagina's
    zelf worden niet als lid opgeleverd, alleen als tak in categorie_pad."""
    pywikibot = _import_pywikibot()
    prefix = "Categorie:" if not (":" in root_categorie and root_categorie.split(":", 1)[0].lower() in ("categorie", "category")) else ""
    root = pywikibot.Category(site, prefix + root_categorie)

    gezien: set[str] = set()

    def _walk(cat, pad: list[str]):
        naam = cat.title(with_ns=False)
        if naam in gezien:
            return
        gezien.add(naam)
        for lid in cat.articles(recurse=False):
            yield CategoryTreeEntry(pad, lid.title(), lid.namespace().id)
        for sub in cat.subcategories():
            yield from _walk(sub, pad + [sub.title(with_ns=False)])

    yield from _walk(root, [root.title(with_ns=False)])


def push_page(site, title: str, new_text: str, base_revid: int | None, summary: str) -> PageResult:
    """Vlak vóór opslaan herophalen en vergelijken met base_revid (uit
    revisies.json of .work/sync/<doel>.json) -- afwijking = iemand anders
    wijzigde de pagina sinds ophalen."""
    pywikibot = _import_pywikibot()
    current = pywikibot.Page(site, title)
    current_revid = current.latest_revision_id if current.exists() else None
    if base_revid is not None and current_revid != base_revid:
        raise ConflictError(f"'{title}' is gewijzigd sinds ophalen ({base_revid} -> {current_revid})")
    current.text = new_text
    current.save(summary=summary, minor=False)
    current.text = None
    saved = pywikibot.Page(site, title)
    if saved.text.rstrip("\n") != new_text.rstrip("\n"):
        raise SyncError(f"'{title}': live tekst wijkt na opslaan af van lokaal.")
    return _page_result(title, saved)
