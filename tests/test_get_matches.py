from src.get_matches import get_matches

def test_get_matches(monkeypatch):
    # 가짜 Riot API 응답 / 성공상황
    class FakeResponse:
        status_code = 200
        text = '["KR_123", "KR_456"]'

        def raise_for_status(self):
            pass

        def json(self):
            return ["KR_123", "KR_456"]

    # 실제 requests.get 대신 실행할 가짜 함수
    def fake_get(url, params, headers, timeout):
        assert "matches/by-puuid/" in url
        assert params["queue"] == 420
        assert params["count"] == 5
        assert timeout == 15

        return FakeResponse()

    # requests.get을 가짜 함수로 교체
    monkeypatch.setattr(
        "src.get_matches.requests.get",
        fake_get
    )

    result = get_matches()
    assert result == ["KR_999"]
    # assert result == ["KR_123", "KR_456"]