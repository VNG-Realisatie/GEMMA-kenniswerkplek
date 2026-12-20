"""Inloggen op een sync-doel met omgevingsvariabelen (docs/onderbouwing.md 5.10a), met een nep-pywikibot."""
import sys
import types

import pytest

from llmwiki import sync

WIKI_YAML = {
    "key": "gemma-online",
    "geheimen_voorvoegsel": "T",
    "hoofddoel": "redactie",
    "doelen": {
        "redactie": {"server": "https://redactie.example.org"},
        "staging": {"server": "https://staging.example.org", "http_toegang": True},
    },
}


@pytest.fixture
def nep(monkeypatch, tmp_path):
    monkeypatch.setattr(sync, "REPO_ROOT", tmp_path)
    monkeypatch.setenv("LLMWIKI_GEHEIMEN", "omgeving")
    logins = []
    sessies = set()  # (code, gebruiker) met een geldige sessiecookie

    class Site:
        def __init__(self, code, family, user=None):
            self.code, self.family, self.user = code, family, user
            self.ingelogd = False

        def login(self, cookie_only=False):
            if not cookie_only or (self.code, self.user) in sessies:
                self.ingelogd = True

        def logged_in(self):
            return self.ingelogd

    class ClientLoginManager:
        def __init__(self, site, user, password):
            self.site, self.username, self.password = site, user, password
            self.login_name = user

        def login(self):
            if (self.site.code, self.username) in sessies:
                raise AssertionError("Cannot log in when using BotPasswordSessionProvider sessions")
            logins.append((self.site.code, self.login_name, self.password))
            sessies.add((self.site.code, self.username))
            return True

    config = types.SimpleNamespace(authenticate={}, register_families_folder=lambda pad: None)
    module = types.SimpleNamespace(Site=Site, config=config, login=types.SimpleNamespace(ClientLoginManager=ClientLoginManager))
    monkeypatch.setitem(sys.modules, "pywikibot", module)
    return types.SimpleNamespace(logins=logins, config=config)


def test_ontbrekende_variabelen_geven_duidelijke_fout(nep, monkeypatch):
    monkeypatch.delenv("T_REDACTIE_BOTUSER", raising=False)
    monkeypatch.setenv("T_REDACTIE_BOTPASS", "geheim")
    with pytest.raises(sync.SyncError, match="T_REDACTIE_BOTUSER"):
        sync.get_site(WIKI_YAML, "site")
    assert nep.logins == []


def test_botwachtwoord_uit_omgeving(nep, monkeypatch):
    monkeypatch.setenv("T_REDACTIE_BOTUSER", "Mark@llmwiki")
    monkeypatch.setenv("T_REDACTIE_BOTPASS", "geheim")
    site = sync.get_site(WIKI_YAML, "site")
    assert site.user == "Mark" and site.ingelogd
    assert nep.logins == [("redactie", "Mark@llmwiki", "geheim")]


def test_staging_zet_http_toegang(nep, monkeypatch):
    for naam, waarde in (("T_STAGING_BOTUSER", "Mark@llmwiki"), ("T_STAGING_BOTPASS", "geheim"),
                         ("T_STAGING_HTTPAUTH_USER", "vng"), ("T_STAGING_HTTPAUTH_PASS", "http-geheim")):
        monkeypatch.setenv(naam, waarde)
    sync.get_site(WIKI_YAML, "staging")
    assert nep.config.authenticate == {"staging.example.org": ("vng", "http-geheim")}


def test_zonder_inlogblok_eigen_configuratie(nep):
    site = sync.get_site({"key": "gemma-online", "hoofddoel": "redactie", "doelen": WIKI_YAML["doelen"]}, "site")
    assert site.user is None and site.ingelogd and nep.logins == []


def test_tweede_keer_hergebruikt_de_sessie(nep, monkeypatch):
    monkeypatch.setenv("T_REDACTIE_BOTUSER", "Mark@llmwiki")
    monkeypatch.setenv("T_REDACTIE_BOTPASS", "geheim")
    sync.get_site(WIKI_YAML, "site")
    site = sync.get_site(WIKI_YAML, "site")  # zou falen als opnieuw werd ingelogd
    assert site.ingelogd and len(nep.logins) == 1


def test_family_uit_doelen(tmp_path):
    tekst = sync._family_tekst("gemmaonline", WIKI_YAML["doelen"])
    compile(tekst, "family", "exec")
    assert "'staging': 'staging.example.org'" in tekst and "name = 'gemmaonline'" in tekst
