
import pandas as pd
from database import save_settlement_results

# Load trades
trades = pd.read_csv("validation_report.csv")

# Simulated available cash and securities
available_cash = 10000
available_securities = 50

# Store settlement results
settlement_results = []

for _, trade in trades.iterrows():

    trade_id = trade["trade_id"]
    quantity = trade["quantity"]
    price = trade["price"]
    side = trade["side"]

    amount = quantity * price

    # Reject invalid trades
    if trade["validation_result"] != "VALID":
        status = "Rejected"
        reason = "Trade validation failed"

    # BUY transaction
    elif side == "BUY":

        if available_cash >= amount:
            available_cash -= amount
            available_securities += quantity
            status = "Settled"
            reason = "Successful settlement"

        else:
            status = "Failed"
            reason = "Insufficient cash"

    # SELL transaction
    elif side == "SELL":

        if available_securities >= quantity:
            available_securities -= quantity
            available_cash += amount
            status = "Settled"
            reason = "Successful settlement"

        else:
            status = "Failed"
            reason = "Insufficient securities"

    else:
        status = "Failed"
        reason = "Invalid transaction side"

    settlement_results.append({
        "trade_id": trade_id,
        "side": side,
        "amount": amount,
        "settlement_status": status,
        "failure_reason": reason
    })

# Create settlement report
settlement_report = pd.DataFrame(settlement_results)

# Save settlement results to PostgreSQL
save_settlement_results(settlement_report)

print("\nSettlement results successfully saved to PostgreSQL!")

print("\nSETTLEMENT MONITORING REPORT")
print(settlement_report.to_string(index=False))

# Export report
settlement_report.to_csv("settlement_report.csv", index=False)

print("\nSettlement report successfully exported!")
