

import pandas as pd
from database import save_reconciliation_results

# Load internal reports
internal = pd.read_csv("settlement_report.csv")
trades = pd.read_csv("validation_report.csv")
custodian = pd.read_csv("custodian_statement.csv")

# Add trade quantity to internal settlement data
internal = pd.merge(
    internal,
    trades[["trade_id", "quantity"]],
    on="trade_id",
    how="left"
)

# Compare internal and custodian records
reconciliation = pd.merge(
    internal,
    custodian,
    on="trade_id",
    how="outer",
    indicator=True
)

results = []

for _, trade in reconciliation.iterrows():

    if trade["_merge"] != "both":
        status = "MISSING TRADE"
        reason = "Trade missing in one system"

    elif trade["settlement_status"] != trade["custodian_status"]:
        status = "STATUS MISMATCH"
        reason = "Different settlement status"

    elif trade["settlement_status"] == "Settled" and abs(
        trade["amount"] - trade["actual_cash"]
    ) > 0.01:
        status = "CASH MISMATCH"
        reason = "Cash amount difference"

    elif trade["settlement_status"] == "Settled" and (
        trade["quantity"] != trade["actual_quantity"]
    ):
        status = "QUANTITY MISMATCH"
        reason = "Expected and actual quantity differ"

    else:
        status = "MATCHED"
        reason = "No difference found"

    results.append({
        "trade_id": trade["trade_id"],
        "reconciliation_status": status,
        "reason": reason
    })

# Create reconciliation report
report = pd.DataFrame(results)

# Save reconciliation results to PostgreSQL
save_reconciliation_results(report)

print("\nReconciliation results successfully saved to PostgreSQL!")

print("\nRECONCILIATION REPORT")
print(report.to_string(index=False))

# Export report
report.to_csv("reconciliation_report.csv", index=False)

print("\nReconciliation report successfully exported!")
