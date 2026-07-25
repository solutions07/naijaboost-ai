import os
import sqlalchemy
from alembic.config import Config
from alembic import command

# Use sqlite to generate the initial migration
os.environ["DATABASE_URL"] = "sqlite:///temp.db"
alembic_cfg = Config("alembic.ini")
command.revision(alembic_cfg, autogenerate=True, message="Initial schema")
