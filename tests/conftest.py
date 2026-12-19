import pytest
from fastapi.testclient import TestClient

from app.database.connection import sync_engine
from app.database.models import Base
from app.main import app


@pytest.fixture(scope="session", autouse=True)
def database():
    Base.metadata.create_all(bind=sync_engine)
    yield


@pytest.fixture
def client(database):
    with TestClient(app) as test_client:
        with sync_engine.begin() as connection:
            connection.exec_driver_sql("DELETE FROM tasks")
        yield test_client
