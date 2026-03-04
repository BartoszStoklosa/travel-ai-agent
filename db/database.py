from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from pathlib import Path
from typing import Optional

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "travel_assistant.db"


class DataBase:
    def __init__(self, db_path: Optional[Path | str] = None):
        self.db_path = Path(db_path) if db_path is not None else DB_PATH
        self.engine = None
        self.SessionLocal = None
        # lazy init engine/session
        self.get_engine()

    def get_engine(self, echo: bool = False):
        """Create and return SQLAlchemy engine for this instance."""
        # ensure parent dir exists
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        if self.engine is None:
            self.engine = create_engine(f"sqlite:///{self.db_path}", connect_args={"check_same_thread": False}, echo=echo)
        return self.engine

    def get_session(self):
        """Return a new session bound to this instance's engine."""
        if self.SessionLocal is None:
            if self.engine is None:
                self.get_engine()
            self.SessionLocal = sessionmaker(bind=self.engine)
        return self.SessionLocal()

    def init_db(self, echo: bool = False):
        """Create DB file and tables (caller should import Base.metadata elsewhere)."""
        engine = self.get_engine(echo=echo)
        # import models' Base and create tables
        try:
            from .models import Base as ModelsBase
            ModelsBase.metadata.create_all(engine)
        except Exception:
            # if models cannot be imported, still return engine
            pass
        return engine


# module-level convenience instance and helpers
default_db = DataBase()

def init_db(db_path: Optional[Path | str] = None, echo: bool = False):
    db = DataBase(db_path) if db_path is not None else default_db
    return db.init_db(echo=echo)

def get_session():
    return default_db.get_session()