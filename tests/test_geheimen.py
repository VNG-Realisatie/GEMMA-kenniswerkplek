"""Bron van de inloggegevens (KeePassXC of omgeving) en de MCP-configuratie, zonder KeePassXC."""
import json
import subprocess

import pytest

from llmwiki import cli, geheimen, mcp
from llmwiki import keepass as keepass_mod

SERVER = "https://staging.example.org"
BOT = {"name": "GEMMA staging bot", "login": "Jan@llmwiki", "password": "bot-geheim"}
TOEGANG = {"name": "GEMMA staging toegang server", "login": "vng", "password": "http-geheim"}
BROWSER = {"name": "mijn login", "login": "Jan", "password": "browser-geheim"}


@pytest.fixture
def keepass(monkeypatch):
    items: list[dict] = []
    monkeypatch.delenv("LLMWIKI_GEHEIMEN", raising=False)
    monkeypatch.setattr(geheimen.shutil, "which", lambda naam: f"/usr/bin/{naam}")

    def run(cmd, **kw):
        assert cmd[-2:] == ["get", "--raw"] and kw["input"] == f"url={SERVER}\n\n"
        return subprocess.CompletedProcess(cmd, 0, json.dumps({"entries": items}), "")

    monkeypatch.setattr(geheimen.subprocess, "run", run)
    for naam in geheimen.omgevingsnamen("T", "staging", True):
        monkeypatch.delenv(naam, raising=False)
    return items


def test_bot_en_toegang_uit_keepass(keepass):
    keepass[:] = [BROWSER, TOEGANG, BOT]
    inlog = geheimen.haal("T", "staging", SERVER, http=True)
    assert inlog.bot == ("Jan@llmwiki", "bot-geheim") and inlog.http == ("vng", "http-geheim")
    assert inlog.bron == "KeePassXC" and "geheim" not in repr(inlog)


def test_twee_botaccounts_geeft_titels_zonder_wachtwoord(keepass):
    keepass[:] = [BOT, {"name": "oud", "login": "Jan@oud", "password": "oud-geheim"}]
    with pytest.raises(geheimen.GeheimenError) as fout:
        geheimen.haal("T", "staging", SERVER)
    assert "'oud'" in str(fout.value) and "geheim" not in str(fout.value)


def test_terugval_op_omgeving(keepass, monkeypatch):
    monkeypatch.setenv("T_STAGING_BOTUSER", "Jan@llmwiki")
    monkeypatch.setenv("T_STAGING_BOTPASS", "uit-omgeving")
    assert geheimen.haal("T", "staging", SERVER).bron == "omgevingsvariabelen"
    monkeypatch.setenv("LLMWIKI_GEHEIMEN", "keepass")
    with pytest.raises(geheimen.GeheimenError):
        geheimen.haal("T", "staging", SERVER)


def _wiki(mcp_stand="schrijven"):
    return {
        "key": "gemma-online", "geheimen_voorvoegsel": "T", "hoofddoel": "redactie",
        "doelen": {
            "redactie": {"server": "https://redactie.example.org", "mcp": mcp_stand},
            "staging": {"server": SERVER, "mcp": "uit"},
        },
    }


def test_mcp_config_zonder_waarden(monkeypatch):
    monkeypatch.setenv("LLMWIKI_GEHEIMEN", "omgeving")
    monkeypatch.setenv("T_REDACTIE_BOTUSER", "Jan@llmwiki")
    monkeypatch.setenv("T_REDACTIE_BOTPASS", "bot-geheim")
    config, omgeving, _ = mcp.bouw(_wiki())
    assert list(config["wikis"]) == ["gemma-online"] and config["readOnly"] is False
    assert "geheim" not in json.dumps(config) and "bot-geheim" in omgeving.values()


def test_mcp_zonder_inloggegevens_is_alleen_lezen(monkeypatch):
    monkeypatch.setenv("LLMWIKI_GEHEIMEN", "omgeving")
    monkeypatch.delenv("T_REDACTIE_BOTUSER", raising=False)
    config, omgeving, meldingen = mcp.bouw(_wiki())
    assert config["readOnly"] is True and omgeving == {} and "alleen-lezen" in meldingen[0]


def test_installatie_weigert_afwijkende_download(monkeypatch, tmp_path):
    monkeypatch.setattr(keepass_mod.platform, "system", lambda: "Linux")
    monkeypatch.setattr(keepass_mod.platform, "machine", lambda: "x86_64")
    monkeypatch.setattr(keepass_mod, "_download", lambda url: b"iets anders")
    monkeypatch.setattr(geheimen, "installatiepad", lambda: tmp_path / geheimen.HELPER)
    with pytest.raises(keepass_mod.InstallatieError, match="niets geïnstalleerd"):
        keepass_mod.installeer()
    assert not (tmp_path / geheimen.HELPER).exists()


def test_zonder_terminal_geen_vraag(monkeypatch):
    monkeypatch.setattr(geheimen, "helper_pad", lambda: None)
    monkeypatch.setattr(keepass_mod.sys.stdin, "isatty", lambda: False, raising=False)
    monkeypatch.setattr(keepass_mod, "installeer", lambda: pytest.fail("niet installeren zonder vraag"))
    assert keepass_mod.instellen() == keepass_mod.GEEN_KEEPASS


def test_log_mcp_vraagt_akkoord(tmp_path):
    (tmp_path / "wiki.yaml").write_text("key: w\ntype: sync\n", encoding="utf-8")
    basis = ["log-mcp", "--wiki", str(tmp_path), "--titel", "Pagina", "--actie", "wijzigen", "--revisie", "123"]
    assert cli.main(basis + ["--akkoord-woord", "ja"]) == 1
    assert not (tmp_path / "log.md").exists()
    assert cli.main(basis + ["--akkoord-woord", "AKKOORD"]) == 0
    assert "| mcp-wijzigen | Pagina | site | chat | 123 |" in (tmp_path / "log.md").read_text(encoding="utf-8")
