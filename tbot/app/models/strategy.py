from sqlalchemy import Column, Integer, String, JSON
from sqlalchemy.orm import relationship
from tbot.app.db.session import Base

class Strategy(Base):
    __tablename__ = "strategies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    broker = Column(String)
    market = Column(String)
    rules = Column(JSON)
