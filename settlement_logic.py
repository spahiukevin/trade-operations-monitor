def process_settlement(trade, available_cash, available_securities):

    quantity = trade["quantity"]
    price = trade["price"]
    side = trade["side"]

    amount = quantity * price

    # Reject invalid trades
    if trade.get("validation_result", "VALID") != "VALID":
        return "Rejected", "Trade validation failed"

    # BUY transaction
    elif side == "BUY":

        if available_cash >= amount:
            return "Settled", "Successful settlement"

        else:
            return "Failed", "Insufficient cash"

    # SELL transaction
    elif side == "SELL":

        if available_securities >= quantity:
            return "Settled", "Successful settlement"

        else:
            return "Failed", "Insufficient securities"

    else:
        return "Failed", "Invalid transaction side"
