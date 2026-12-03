
import json
from src.get_match_details import save_match


def test_save_new_match(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    match_data = {
        "match_id": "TEST_001",
        "champion": "Ahri",
        "kills": 10,
        "deaths": 2,
        "assists": 5,
        "result": "Win"
    }

    save_match(match_data)

    with open("faker_matches.json", "r", encoding="utf-8") as f:
        saved_matches = json.load(f)

    assert len(saved_matches) == 1
    assert saved_matches[0]["match_id"] == "TEST_001"


def test_duplicate_match_not_saved(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    match_data = {
        "match_id": "TEST_001",
        "champion": "Ahri",
        "kills": 10,
        "deaths": 2,
        "assists": 5,
        "result": "Win"
    }

    save_match(match_data)
    save_match(match_data)

    with open("faker_matches.json", "r", encoding="utf-8") as f:
        saved_matches = json.load(f)

    assert len(saved_matches) == 1
