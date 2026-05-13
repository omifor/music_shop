import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from model.base import Base
import model  # noqa: F401 — registers all ORM models with Base.metadata

from main import app
from database import get_db

# StaticPool ensures all connections share the same in-memory SQLite instance
TEST_DB_URL = "sqlite:///:memory:"

USER_EMAIL = "test@example.com"
USER_DATA = {"username": "testuser", "email": USER_EMAIL, "password": "password123"}


@pytest.fixture
def db_session():
    engine = create_engine(
        TEST_DB_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def created_user(client):
    r = client.post("/user", json=USER_DATA)
    assert r.status_code == 200
    return r.json()


@pytest.fixture
def auth_headers(created_user):
    return {"Authorization": f"Bearer {USER_EMAIL}"}
