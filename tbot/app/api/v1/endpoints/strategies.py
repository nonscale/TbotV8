from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from tbot.app.crud import crud_strategy
from tbot.app.schemas.strategy import Strategy, StrategyCreate
from tbot.app.api.v1 import deps

router = APIRouter()


@router.post("/", response_model=Strategy)
def create_strategy(
    *,
    db: Session = Depends(deps.get_db),
    strategy_in: StrategyCreate,
):
    """
    Create new strategy.
    """
    strategy = crud_strategy.create_strategy(db=db, strategy=strategy_in)
    return strategy


@router.get("/", response_model=List[Strategy])
def read_strategies(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
):
    """
    Retrieve strategies.
    """
    strategies = crud_strategy.get_strategies(db, skip=skip, limit=limit)
    return strategies


@router.get("/{strategy_id}", response_model=Strategy)
def read_strategy(
    *,
    db: Session = Depends(deps.get_db),
    strategy_id: int,
):
    """
    Get strategy by ID.
    """
    strategy = crud_strategy.get_strategy(db, strategy_id=strategy_id)
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    return strategy
