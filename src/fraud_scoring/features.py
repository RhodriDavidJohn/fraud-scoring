import polars as pl

FEATURES = [
    "step",
    "nameOrig",
    "amount",
    "log_amount",
    "hour",
    "sender_prev_txns",
    "type",
    "is_transfer",
    "is_cash_out",
]


def build_features(df: pl.LazyFrame) -> pl.LazyFrame:
    """Build model features from raw PaySim-style transactions."""
    return (
        df.sort("step")
        .with_columns(
            pl.col("amount").log1p().alias("log_amount"),
            (pl.col("step") % 24).alias("hour"),
            # transactions this sender made BEFORE this one (no look-ahead)
            (pl.col("step").cum_count().over("nameOrig") - 1).alias("sender_prev_txns"),
            (pl.col("type") == "TRANSFER").cast(pl.Int8).alias("is_transfer"),
            (pl.col("type") == "CASH_OUT").cast(pl.Int8).alias("is_cash_out"),
        )
        .select(FEATURES)
    )
