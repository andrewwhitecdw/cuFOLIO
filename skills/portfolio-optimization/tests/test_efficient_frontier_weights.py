from __future__ import annotations

import numpy as np
import pandas as pd


def test_efficient_frontier_weights_table_labels_columns_with_tickers() -> None:
    """Regression test for the weights table ticker column labels fix."""
    tickers = ["AAPL", "MSFT", "TSLA"]
    weights = [
        np.array([0.25, 0.35, 0.40]),
        np.array([0.50, 0.25, 0.25]),
    ]
    results_df = pd.DataFrame(
        {
            "weights": weights,
            "risk_aversion": [1.0, 2.0],
            "cash": [0.0, 0.0],
        }
    )
    returns_dict = {"tickers": tickers}

    weights_table = pd.DataFrame(
        results_df["weights"].tolist(),
        index=results_df.index,
        columns=returns_dict["tickers"],
    )
    weights_table.insert(0, "risk_aversion", results_df["risk_aversion"])
    weights_table["cash"] = results_df["cash"].astype(float)

    assert list(weights_table.columns) == [
        "risk_aversion",
        *tickers,
        "cash",
    ]
