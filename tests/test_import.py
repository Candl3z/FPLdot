"""Test FPL Data and Optimization Tool."""

import fpl_data_and_optimization_tool


def test_import() -> None:
    """Test that the app can be imported."""
    assert isinstance(fpl_data_and_optimization_tool.__name__, str)
