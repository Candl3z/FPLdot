"""Test FPL Data and Optimization Tool."""

import fpl_data_and_optimization_tool
from fpl_data_and_optimization_tool.postgres_connect import connect_to_postgres


def test_import() -> None:
    """Test that the app can be imported."""
    assert isinstance(fpl_data_and_optimization_tool.__name__, str)


def test_connection() -> None:
    """Test that a connection to the PostgreSQL database can be established."""
    connection, cursor = connect_to_postgres()
    assert connection is not None
    assert cursor is not None
