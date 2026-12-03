import pandas as pd


def validate_trade(trade):

    errors = []

    # Check quantity
    if trade["quantity"] <= 0:
        errors.append("Invalid quantity")

    # Check price
    if trade["price"] <= 0:
        errors.append("Invalid price")

    # Check trade and settlement dates
    trade_date = pd.to_datetime(trade["trade_date"])
    settlement_date = pd.to_datetime(trade["settlement_date"])

    if settlement_date < trade_date:
        errors.append("Invalid settlement date")

    # Return validation result
    if errors:
        return "INVALID: " + ", ".join(errors)

    return "VALID"
