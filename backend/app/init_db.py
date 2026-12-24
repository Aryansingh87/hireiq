from sqlalchemy import text

from app import models  # noqa: F401  (importing registers the tables)
from app.database import Base, engine


def init():
    with engine.begin() as conn:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    Base.metadata.create_all(engine)
    print("Tables created")


if __name__ == "__main__":
    init()