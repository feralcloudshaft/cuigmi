# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Market data adapters and context builders."""

from src.data.dhan_adapter import DhanReadOnlyAdapter, FORBIDDEN_DHAN_METHODS, create_market_data_source
from src.data.fixtures import FixtureMarketData, ensure_fixture_files
from src.data.market_context import build_market_context

__all__ = [
    "DhanReadOnlyAdapter",
    "FORBIDDEN_DHAN_METHODS",
    "FixtureMarketData",
    "build_market_context",
    "create_market_data_source",
    "ensure_fixture_files",
]
