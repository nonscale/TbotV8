from tbot.app.db.session import Base, engine
from tbot.app.db.base import Strategy

print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("Database tables created.")
