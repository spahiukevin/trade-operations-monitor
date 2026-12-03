
import pandas as pd
from database import save_exceptions

# Load settlement report
settlements = pd.read_csv("settlement_report.csv")

# Store exceptions
exceptions = []

# Analyse each settlement
for _, trade in settlements.iterrows():

    if trade["settlement_status"] == "Failed":

        if trade["failure_reason"] == "Insufficient cash":
            action = "Check available cash balance"

        elif trade["failure_reason"] == "Insufficient securities":
            action = "Check available securities"

        else:
            action = "Investigate settlement failure"

        exceptions.append({
            "trade_id": trade["trade_id"],
            "status": trade["settlement_status"],
            "reason": trade["failure_reason"],
            "amount": trade["amount"],
            "suggested_action": action
        })

    elif trade["settlement_status"] == "Rejected":

        action = "Review trade validation errors"

        exceptions.append({
            "trade_id": trade["trade_id"],
            "status": trade["settlement_status"],
            "reason": trade["failure_reason"],
            "amount": trade["amount"],
            "suggested_action": action
        })

# Create exceptions report
exceptions_report = pd.DataFrame(exceptions)

# Save exceptions to PostgreSQL
save_exceptions(exceptions_report)

print("\nExceptions successfully saved to PostgreSQL!")

# Display report
print("\nEXCEPTION MANAGEMENT REPORT")

if not exceptions_report.empty:
    print(exceptions_report.to_string(index=False))
else:
    print("No exceptions found.")

# Export report
exceptions_report.to_csv("exceptions_report.csv", index=False)

print("\nException report successfully exported!")
