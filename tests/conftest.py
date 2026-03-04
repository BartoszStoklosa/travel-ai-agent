import pytest
from pathlib import Path

@pytest.fixture
def tmp_db_path(tmp_path: Path) -> Path:
    """Provide a temporary sqlite db path for tests."""
    return tmp_path / "test_travel_assistant.db"
