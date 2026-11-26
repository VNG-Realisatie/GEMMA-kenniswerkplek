"""tools/signalen.py: PvE-ID's, sleutelwoorden, statusgeschiedenis en dekking, zonder netwerk of bestanden."""
import importlib.util
from pathlib import Path

# Laden via het pad: een andere wiki heeft ook een module `signalen`.
_spec = importlib.util.spec_from_file_location("sc_signalen", Path(__file__).resolve().parents[1] / "signalen.py")
signalen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(signalen)


def _issue(**extra) -> dict:
    basis = {
        "number": 1, "title": "Als beheerder wil ik iets", "url": "u", "state": "CLOSED", "stateReason": "COMPLETED",
        "parent": None, "subIssues": {"nodes": []}, "author": {"login": "a"}, "authorAssociation": "MEMBER",
        "labels": {"nodes": []}, "closedByPullRequestsReferences": {"nodes": []},
        "comments": {"nodes": []}, "timelineItems": {"nodes": []}, "project": {"PvE": 12.1, "Status": "Accepted"},
    }
    return basis | extra


def _status(wie: str, van: str, naar: str, project: int = signalen.PROJECT) -> dict:
    return {"__typename": "ProjectV2ItemStatusChangedEvent", "createdAt": "2025-01-01T00:00:00Z", "actor": {"login": wie},
            "previousStatus": van, "status": naar, "project": {"number": project}}


def test_pve_id_zonder_decimalen_en_met_alias():
    assert signalen.pve_id(30.0) == "30"
    assert signalen.pve_id(12.1) == "12a"
    assert signalen.pve_id(None) is None


def test_afwijzing_gaat_voor_akkoord():
    treffers = signalen.sleutelwoorden("Issue is gesloten, maar niet geaccepteerd. Automation zet hem op Accepted.")
    assert [(t["soort"], t["woord"]) for t in treffers] == [
        ("afwijzing", "niet geaccepteerd"), ("akkoord", "Accepted"), ("automatisering", "Automation")]


def test_sleutelwoord_alleen_als_heel_woord():
    assert signalen.sleutelwoorden("De acceptatieomgeving is bijgewerkt.") == []


def test_accepted_door_is_de_laatste_wijziging_naar_accepted_in_dit_project():
    issue = _issue(timelineItems={"nodes": [
        _status("conduction", "Review", "Accepted"),
        _status("vng", "Accepted", "In Progress"),
        _status("github-project-automation", "In Progress", "Accepted"),
        _status("ander", "Todo", "Accepted", project=99),
    ]})
    s = signalen.signalen_issue(issue, {})
    assert s["accepted_door"] == "github-project-automation"
    assert len(s["statusgeschiedenis"]) == 3
    assert s["pve"] == "12a"


def test_reacties_van_automatisering_tellen_niet_mee():
    issue = _issue(comments={"nodes": [
        {"author": {"login": "github-actions"}, "authorAssociation": "CONTRIBUTOR", "createdAt": "t", "url": "u", "body": "Bedankt! akkoord"},
        {"author": {"login": "vng"}, "authorAssociation": "MEMBER", "createdAt": "t", "url": "u2", "body": "Getest en goedgekeurd."},
    ]})
    s = signalen.signalen_issue(issue, {})
    assert s["reageerders"] == [{"login": "vng", "rol": "member", "aantal": 1}]
    assert [k["reactie"] for k in s["sleutelreacties"]] == [2]


def test_gekoppelde_pr_met_merge_status():
    pr = {"merged": True, "mergedBy": {"login": "m"}, "title": "t"}
    issue = _issue(closedByPullRequestsReferences={"nodes": [{"number": 5, "repository": {"nameWithOwner": "o/r"}}]})
    assert signalen.signalen_issue(issue, {("o/r", 5): pr})["prs"] == [
        {"pr": "o/r#5", "hoe": "sluit het issue", "gemerged": True, "gemerged_door": "m", "titel": "t"}]


def test_pve_eisen_en_dekking():
    md = "## PvE\n\n| ID | Prioriteit |\n| --- | --- |\n| 1 | Eis |\n| 12a | Eis |\n| 2 | Wens |\n\n## Sheet1\n\n| ID |\n| --- |\n| 99 |\n"
    eisen = signalen.pve_eisen(md)
    assert list(eisen) == ["1", "12a", "2"]
    dek = signalen.dekking([{"nummer": 3, "pve": "1"}, {"nummer": 4, "pve": "1"}, {"nummer": 5, "pve": "7"},
                            {"nummer": 6, "pve": None}], eisen)
    assert dek["zonder_issue"] == ["12a", "2"]
    assert dek["meer_issues"] == {"1": [3, 4]}
    assert dek["onbekend_in_pve"] == {"7": [5]}
    assert dek["issues_zonder_pve"] == [6]
