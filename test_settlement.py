from settlement_logic import process_settlement


def test_buy_with_sufficient_cash():
    trade = {
        "quantity": 100,
        "price": 50,
        "side": "BUY",
        "validation_result": "VALID"
    }

    status, reason = process_settlement(trade, 10000, 50)

    assert status == "Settled"
    assert reason == "Successful settlement"


def test_buy_with_insufficient_cash():
    trade = {
        "quantity": 100,
        "price": 50,
        "side": "BUY",
        "validation_result": "VALID"
    }

    status, reason = process_settlement(trade, 1000, 50)

    assert status == "Failed"
    assert reason == "Insufficient cash"


def test_sell_with_sufficient_securities():
    trade = {
        "quantity": 50,
        "price": 100,
        "side": "SELL",
        "validation_result": "VALID"
    }

    status, reason = process_settlement(trade, 1000, 100)

    assert status == "Settled"
    assert reason == "Successful settlement"


def test_sell_with_insufficient_securities():
    trade = {
        "quantity": 100,
        "price": 50,
        "side": "SELL",
        "validation_result": "VALID"
    }

    status, reason = process_settlement(trade, 1000, 20)

    assert status == "Failed"
    assert reason == "Insufficient securities"


def test_invalid_trade_is_rejected():
    trade = {
        "quantity": 0,
        "price": 50,
        "side": "BUY",
        "validation_result": "INVALID: Invalid quantity"
    }

    status, reason = process_settlement(trade, 10000, 50)

    assert status == "Rejected"
    assert reason == "Trade validation failed"
