from reconciliation_logic import check_reconciliation


def test_matched_trade():
    result = check_reconciliation(
        "Settled", "Settled",
        5000, 5000,
        100, 100
    )

    assert result == "MATCHED"


def test_status_mismatch():
    result = check_reconciliation(
        "Failed", "Settled",
        5000, 5000,
        100, 100
    )

    assert result == "STATUS MISMATCH"


def test_cash_mismatch():
    result = check_reconciliation(
        "Settled", "Settled",
        5000, 4500,
        100, 100
    )

    assert result == "CASH MISMATCH"


def test_quantity_mismatch():
    result = check_reconciliation(
        "Settled", "Settled",
        5000, 5000,
        100, 80
    )

    assert result == "QUANTITY MISMATCH"
