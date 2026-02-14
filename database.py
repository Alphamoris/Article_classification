from datetime import datetime, timezone

import bcrypt
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

from config import get_database_url

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    login_logs = relationship("LoginLog", back_populates="user", cascade="all, delete-orphan")


class LoginLog(Base):
    __tablename__ = "login_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    login_timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    selected_model = Column(String(100), nullable=True)
    user = relationship("User", back_populates="login_logs")


_engine = None
_SessionLocal = None


def _get_engine():
    global _engine
    if _engine is None:
        url = get_database_url()
        _engine = create_engine(url, pool_pre_ping=True, echo=False)
    return _engine


def get_session():
    global _SessionLocal
    if _SessionLocal is None:
        _SessionLocal = sessionmaker(bind=_get_engine())
    return _SessionLocal()


def init_db():
    engine = _get_engine()
    Base.metadata.create_all(engine)


def create_user(username, password):
    session = get_session()
    try:
        existing = session.query(User).filter_by(username=username).first()
        if existing:
            return False, "Username already exists."
        hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        user = User(username=username, password_hash=hashed.decode("utf-8"))
        session.add(user)
        session.commit()
        return True, "Account created successfully."
    except Exception as e:
        session.rollback()
        return False, str(e)
    finally:
        session.close()


def authenticate_user(username, password):
    session = get_session()
    try:
        user = session.query(User).filter_by(username=username).first()
        if not user:
            return False, None
        if bcrypt.checkpw(password.encode("utf-8"), user.password_hash.encode("utf-8")):
            return True, user.id
        return False, None
    finally:
        session.close()


def log_login(user_id, selected_model=None):
    session = get_session()
    try:
        log = LoginLog(user_id=user_id, selected_model=selected_model)
        session.add(log)
        session.commit()
    except Exception:
        session.rollback()
    finally:
        session.close()
