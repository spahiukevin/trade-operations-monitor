from validation import validate_trade


def test_valid_trade():
    trade = {
        "quantity": 100,
        "price": 50,
        "trade_date": "2026-11-20",
        "settlement_date": "2026-11-24"
    }

    assert validate_trade(trade) == "VALID"


def test_invalid_quantity():
    trade = {
        "quantity": 0,
        "price": 50,
        "trade_date": "2026-11-20",
        "settlement_date": "2026-11-24"
    }

    assert "Invalid quantity" in validate_trade(trade)


def test_invalid_price():
    trade = {
        "quantity": 100,
        "price": -10,
        "trade_date": "2026-11-20",
        "settlement_date": "2026-11-24"
    }

    assert "Invalid price" in validate_trade(trade)


def test_invalid_settlement_date():
    trade = {
        "quantity": 100,
        "price": 50,
        "trade_date": "2026-11-25",
        "settlement_date": "2026-11-20"
    }

    assert "Invalid settlement date" in validate_trade(trade)
