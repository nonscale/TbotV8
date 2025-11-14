from typing import List
from tbot.app.core.brokers.upbit import UpbitBroker

class Scanner:
    def __init__(self, broker: UpbitBroker):
        self.broker = broker

    def run_first_scan(self) -> List[str]:
        """
        1차 스캔을 수행합니다.
        브로커를 통해 전체 티커를 가져온 후, 기본적인 필터링을 적용합니다.
        """
        all_tickers = self.broker.get_all_tickers()
        print(f"Scanner: Found {len(all_tickers)} tickers for the first scan.")

        # TODO: 여기에 실제 1차 필터링 로직을 추가해야 합니다.
        # 예: 거래대금, 시가총액 기준 필터링
        # 지금은 모든 티커를 그대로 반환합니다.
        filtered_tickers = all_tickers

        print(f"Scanner: {len(filtered_tickers)} tickers passed the first scan.")
        return filtered_tickers
