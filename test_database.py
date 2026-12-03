
import pandas as pd
from unittest.mock import MagicMock

import database


def test_save_settlement_results(monkeypatch):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    monkeypatch.setattr(database, "get_connection", lambda: mock_connection)

    settlements = pd.DataFrame([
        {
            "trade_id": "TRD-TEST-001",
            "side": "BUY",
            "amount": 1000.0,
            "settlement_status": "Settled",
            "failure_reason": "Successful settlement"
        }
    ])

    database.save_settlement_results(settlements)

    mock_cursor.executemany.assert_called_once()
    mock_connection.commit.assert_called_once()
    mock_connection.close.assert_called_once()


def test_save_exceptions(monkeypatch):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    monkeypatch.setattr(
        database,
        "get_connection",
        lambda: mock_connection
    )

    exceptions = pd.DataFrame([
        {
            "trade_id": "TRD-TEST-002",
            "status": "Failed",
            "reason": "Insufficient cash",
            "amount": 2000.0,
            "suggested_action": "Check available cash balance"
        }
    ])

    database.save_exceptions(exceptions)

    mock_cursor.executemany.assert_called_once()
    mock_connection.commit.assert_called_once()
    mock_connection.close.assert_called_once()


def test_save_reconciliation_results(monkeypatch):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    monkeypatch.setattr(
        database,
        "get_connection",
        lambda: mock_connection
    )

    reconciliation = pd.DataFrame([
        {
            "trade_id": "TRD-TEST-003",
            "reconciliation_status": "MATCHED",
            "reason": "No difference found"
        }
    ])

    database.save_reconciliation_results(reconciliation)

    mock_cursor.executemany.assert_called_once()
    mock_connection.commit.assert_called_once()
    mock_connection.close.assert_called_once()
