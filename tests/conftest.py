import os
os.environ["DATABASE_URL"] = "sqlite:///./test_agentconnect.db"
from fastapi.testclient import TestClient
from app.main import app
import pytest

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c
