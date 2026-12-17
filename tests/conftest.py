import polars as pl
import pytest


@pytest.fixture
def features_test_data() -> pl.LazyFrame:
    """Dummy data for tests"""
    return pl.LazyFrame(
        {
            "step": [23, 25, 24, 10, 11, 12],
            "nameOrig": ["C1", "C1", "C1", "C2", "C2", "C2"],
            "amount": [0.0, 1_000_000.0, 1.0, 0, 0, 0],
            "type": [
                "PAYMENT",
                "CASH_OUT",
                "TRANSFER",
                "PAYMENT",
                "TRANSFER",
                "CASH_OUT",
            ],
        }
    )
