from fastapi.testclient import TestClient
from pytest_mock import MockerFixture

def test_run_scan_api(client: TestClient, mocker: MockerFixture):
    # 1. 테스트용 전략을 먼저 생성합니다.
    strategy_response = client.post(
        "/api/v1/strategies/",
        json={"name": "Test Scan Strategy", "broker": "upbit", "market": "KRW", "rules": {}},
    )
    assert strategy_response.status_code == 200
    strategy_id = strategy_response.json()["id"]

    # 2. 백그라운드 함수를 모킹합니다.
    mock_run_scan = mocker.patch(
        "tbot.app.api.v1.endpoints.scans.run_scan_in_background",
        return_value=None
    )

    # 3. 스캔 실행 API를 호출합니다.
    scan_response = client.post(f"/api/v1/scans/{strategy_id}/run")

    # 4. API 응답 및 백그라운드 함수 호출을 검증합니다.
    assert scan_response.status_code == 202, "API should return 202 Accepted"
    assert scan_response.json() == {"message": "Strategy scan started in the background."}

    # 백그라운드 함수가 올바른 인자와 함께 정확히 한 번 호출되었는지 확인합니다.
    mock_run_scan.assert_called_once_with(strategy_id)
