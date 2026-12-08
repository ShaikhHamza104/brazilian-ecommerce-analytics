import pytest

from e_commerce_sales_analysis.db import get_engine


@pytest.fixture(scope="session")
def db_engine():
    """Shared database engine for tests."""
    return get_engine()
