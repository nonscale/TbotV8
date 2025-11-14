from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session

from tbot.app.crud import crud_strategy
from tbot.app.api.v1 import deps
from tbot.app.core.engine import Scanner
from tbot.app.core.brokers.upbit import UpbitBroker

router = APIRouter()

def run_scan_in_background(strategy_id: int):
    """
    백그라운드에서 실제 스캔을 수행하는 함수입니다.
    """
    print(f"Background scan started for strategy_id: {strategy_id}")
    # 여기에 실제 스캔 로직이 들어갑니다.
    # 지금은 간단히 브로커와 스캐너를 초기화하고 실행하는 예시를 보여줍니다.
    broker = UpbitBroker()
    scanner = Scanner(broker=broker)
    filtered_tickers = scanner.run_first_scan()
    print(f"Background scan finished. Found {len(filtered_tickers)} tickers.")


@router.post("/{strategy_id}/run", status_code=202)
def run_strategy_scan(
    *,
    strategy_id: int,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
):
    """
    특정 전략에 대한 스캔을 백그라운드에서 실행합니다.
    """
    strategy = crud_strategy.get_strategy(db, strategy_id=strategy_id)
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")

    background_tasks.add_task(run_scan_in_background, strategy.id)

    return {"message": "Strategy scan started in the background."}
