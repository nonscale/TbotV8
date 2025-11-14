from typing import Any, Dict, List
import httpx
from .base import BaseBroker

class UpbitBroker(BaseBroker):
    """
    업비트 거래소와의 연동을 담당하는 브로커 클래스입니다.
    """
    BASE_URL = "https://api.upbit.com/v1"

    def get_all_tickers(self) -> List[str]:
        """
        업비트에서 거래 가능한 모든 KRW 마켓의 티커 리스트를 가져옵니다.
        """
        try:
            response = httpx.get(f"{self.BASE_URL}/market/all")
            response.raise_for_status()
            data = response.json()
            # KRW 마켓의 티커만 필터링합니다.
            return [item['market'] for item in data if item['market'].startswith('KRW-')]
        except httpx.HTTPStatusError as e:
            print(f"HTTP error occurred: {e}")
            return []
        except Exception as e:
            print(f"An error occurred: {e}")
            return []

    def get_current_price(self, ticker: str) -> float:
        """
        특정 종목의 현재가를 가져옵니다. (미구현)
        """
        raise NotImplementedError

    def get_ohlcv(self, ticker: str, interval: str, limit: int) -> List[Dict[str, Any]]:
        """
        특정 종목의 OHLCV 데이터를 가져옵니다. (미구현)
        """
        raise NotImplementedError
