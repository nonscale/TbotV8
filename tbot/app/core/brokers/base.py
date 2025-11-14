from abc import ABC, abstractmethod
from typing import Any, Dict, List

class BaseBroker(ABC):
    """
    모든 브로커 클래스가 상속해야 하는 추상 기본 클래스입니다.
    """

    @abstractmethod
    def get_all_tickers(self) -> List[str]:
        """
        거래소에서 지원하는 모든 종목의 티커 리스트를 가져옵니다.
        """
        raise NotImplementedError

    @abstractmethod
    def get_current_price(self, ticker: str) -> float:
        """
        특정 종목의 현재가를 가져옵니다.
        """
        raise NotImplementedError

    @abstractmethod
    def get_ohlcv(self, ticker: str, interval: str, limit: int) -> List[Dict[str, Any]]:
        """
        특정 종목의 OHLCV 데이터를 가져옵니다.
        """
        raise NotImplementedError
