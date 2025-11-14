# Import all the models, so that Base has them before being
# imported by Alembic
from tbot.app.db.session import Base  # noqa
from tbot.app.models.strategy import Strategy  # noqa
