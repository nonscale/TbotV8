from sqlalchemy.orm import Session
from tbot.app.models.strategy import Strategy
from tbot.app.schemas.strategy import StrategyCreate


def get_strategy(db: Session, strategy_id: int):
    return db.query(Strategy).filter(Strategy.id == strategy_id).first()


def get_strategies(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Strategy).offset(skip).limit(limit).all()


def create_strategy(db: Session, strategy: StrategyCreate):
    db_strategy = Strategy(**strategy.model_dump())
    db.add(db_strategy)
    db.commit()
    db.refresh(db_strategy)
    return db_strategy
