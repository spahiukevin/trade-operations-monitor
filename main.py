
import pandas as pd
from validation import validate_trade

# Load trades
trades = pd.read_csv("trades.csv")

# Apply validation to every trade
trades["validation_result"] = trades.apply(
    validate_trade, axis=1
)

# Display results
print("\nTRADE VALIDATION RESULTS")
print(trades[["trade_id", "validation_result"]])

# Count valid and invalid trades
valid = (trades["validation_result"] == "VALID").sum()
invalid = (trades["validation_result"] != "VALID").sum()

print("\nVALID TRADES:", valid)
print("INVALID TRADES:", invalid)

# Export validation report
trades.to_csv("validation_report.csv", index=False)

print("\nValidation report successfully exported!")
