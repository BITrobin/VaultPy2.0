"""Pytest fixtures used across the test suite.

Provides an in-memory SQLite `engine` and a `session` fixture. The engine is
registered on `models.database` so application code uses the test database.
"""

import pytest
from sqlmodel import SQLModel, Session, create_engine
import models.database


@pytest.fixture(autouse=True)
def engine():
    """Create an in-memory SQLite engine for each test.

    Creates database tables, assigns the engine to `models.database.engine`,
    and patches controller modules so they use the test engine. Drops tables
    after the test finishes.
    """
    engine = create_engine("sqlite:///:memory:")
    SQLModel.metadata.create_all(engine)

    # Use this test engine in application modules
    models.database.engine = engine

    # Ensure controllers use the test engine too
    import controllers.auth
    import controllers.vault_manager
    controllers.auth.engine = engine
    controllers.vault_manager.engine = engine

    yield engine

    SQLModel.metadata.drop_all(engine)


@pytest.fixture
def session(engine):
    """Yield a SQLModel `Session` to the test engine."""
    with Session(engine) as session:
        yield session