from pydantic import BaseModel
from typing import Optional, Any

class StrategyBase(BaseModel):
    name: str
    description: Optional[str] = None
    broker: str
    market: str
    rules: Any # Using Any for now, will be a more specific type later


class StrategyCreate(StrategyBase):
    pass


class Strategy(StrategyBase):
    id: int

    class Config:
        from_attributes = True
