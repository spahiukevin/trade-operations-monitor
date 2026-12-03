
import pandas as pd
import random
from datetime import date, timedelta

# Reproducible data generation
random.seed(42)

# --------------------------------------------------
# 1. LOAD ORIGINAL DATA
# --------------------------------------------------

trades = pd.read_csv("trades_backup.csv")
original_custodian = pd.read_csv("custodian_statement_backup.csv")

# --------------------------------------------------
# 2. INSTRUMENT UNIVERSE
# --------------------------------------------------

instruments = [
    {
        "isin": "CH0038863350",
        "name": "Nestle AG",
        "asset_class": "Equity",
        "price": 78.50,
        "currency": "CHF"
    },
    {
        "isin": "CH0012221716",
        "name": "ABB Ltd",
        "asset_class": "Equity",
        "price": 62.40,
        "currency": "CHF"
    },
    {
        "isin": "CH0012005267",
        "name": "Novartis AG",
        "asset_class": "Equity",
        "price": 95.00,
        "currency": "CHF"
    },
    {
        "isin": "CH0012032048",
        "name": "Roche Holding AG",
        "asset_class": "Equity",
        "price": 265.00,
        "currency": "CHF"
    },
    {
        "isin": "US0378331005",
        "name": "Apple Inc.",
        "asset_class": "Equity",
        "price": 245.00,
        "currency": "USD"
    },
    {
        "isin": "US5949181045",
        "name": "Microsoft Corp.",
        "asset_class": "Equity",
        "price": 510.00,
        "currency": "USD"
    },
    {
        "isin": "US02079K3059",
        "name": "Alphabet Inc.",
        "asset_class": "Equity",
        "price": 190.00,
        "currency": "USD"
    },
    {
        "isin": "IE00B4L5Y983",
        "name": "iShares Core MSCI World ETF",
        "asset_class": "ETF",
        "price": 110.20,
        "currency": "USD"
    },
    {
        "isin": "IE00B5BMR087",
        "name": "iShares Core S&P 500 ETF",
        "asset_class": "ETF",
        "price": 580.00,
        "currency": "USD"
    },
    {
        "isin": "DE0001102523",
        "name": "German Government Bond",
        "asset_class": "Bond",
        "price": 98.75,
        "currency": "EUR"
    },
    {
        "isin": "FR0000120271",
        "name": "TotalEnergies SE",
        "asset_class": "Equity",
        "price": 58.30,
        "currency": "EUR"
    }
]

counterparties = [
    "Custodian A",
    "Custodian B",
    "Custodian C"
]

# --------------------------------------------------
# 3. GENERATE 480 NEW TRADES
# --------------------------------------------------

new_trades = []

for pair in range(240):

    # 80 pairs per month = 160 trades per month
    if pair < 80:
        start_date = date(2026, 9, 1)
        end_date = date(2026, 9, 30)

    elif pair < 160:
        start_date = date(2026, 10, 1)
        end_date = date(2026, 10, 31)

    else:
        start_date = date(2026, 11, 1)
        end_date = date(2026, 11, 30)

    instrument = random.choice(instruments)

    trade_date = start_date + timedelta(
        days=random.randint(0, (end_date - start_date).days)
    )

    settlement_date = trade_date + timedelta(days=2)

    quantity = random.randint(1, 2)

    price = round(
        instrument["price"] * random.uniform(0.95, 1.05),
        2
    )

    counterparty = random.choice(counterparties)

    # Each pair contains one BUY and one SELL
    for side in ["BUY", "SELL"]:

        trade_id = f"TRD-{10021 + len(new_trades)}"

        new_trades.append({
            "trade_id": trade_id,
            "isin": instrument["isin"],
            "instrument_name": instrument["name"],
            "asset_class": instrument["asset_class"],
            "side": side,
            "quantity": quantity,
            "price": price,
            "currency": instrument["currency"],
            "counterparty": counterparty,
            "trade_date": trade_date,
            "settlement_date": settlement_date,
            "status": "Pending"
        })

new_trades_df = pd.DataFrame(new_trades)

# --------------------------------------------------
# 4. COMBINE ORIGINAL AND NEW TRADES
# --------------------------------------------------

all_trades = pd.concat(
    [trades, new_trades_df],
    ignore_index=True
)

# --------------------------------------------------
# 5. ADD INTENTIONAL VALIDATION ERRORS
# --------------------------------------------------

invalid_ids = random.sample(
    list(new_trades_df["trade_id"]),
    12
)

for i, trade_id in enumerate(invalid_ids):

    index = all_trades.index[
        all_trades["trade_id"] == trade_id
    ][0]

    if i % 3 == 0:
        all_trades.loc[index, "quantity"] = 0

    elif i % 3 == 1:
        all_trades.loc[index, "price"] = -10

    else:
        all_trades.loc[index, "settlement_date"] = (
            all_trades.loc[index, "trade_date"] - timedelta(days=1)
        )

# --------------------------------------------------
# 6. SIMULATE SETTLEMENT FOR CUSTODIAN DATA
# --------------------------------------------------

available_cash = 10000
available_securities = 50

custodian_records = []

for _, trade in all_trades.iterrows():

    trade_id = trade["trade_id"]
    quantity = trade["quantity"]
    price = trade["price"]
    side = trade["side"]

    amount = quantity * price

    # Apply the same validation rules as validation.py
    if quantity <= 0 or price <= 0:
        status = "Rejected"

    elif pd.to_datetime(trade["settlement_date"]) < pd.to_datetime(trade["trade_date"]):
        status = "Rejected"

    elif side == "BUY":

        if available_cash >= amount:
            available_cash -= amount
            available_securities += quantity
            status = "Settled"
        else:
            status = "Failed"

    elif side == "SELL":

        if available_securities >= quantity:
            available_securities -= quantity
            available_cash += amount
            status = "Settled"
        else:
            status = "Failed"

    else:
        status = "Failed"

    # Preserve the original custodian records
    if trade_id in set(original_custodian["trade_id"]):
        continue

    custodian_records.append({
        "trade_id": trade_id,
        "actual_cash": round(amount, 2),
        "actual_quantity": quantity,
        "custodian_status": status
    })

new_custodian_df = pd.DataFrame(custodian_records)

# --------------------------------------------------
# 7. ADD INTENTIONAL RECONCILIATION DIFFERENCES
# --------------------------------------------------

eligible = new_custodian_df[
    new_custodian_df["custodian_status"] == "Settled"
].index.tolist()

if len(eligible) < 12:
    raise RuntimeError(
        "Not enough settled trades to create reconciliation differences."
    )

# Quantity mismatches
for index in eligible[:4]:
    new_custodian_df.loc[index, "actual_quantity"] += 2

# Cash mismatches
for index in eligible[4:8]:
    new_custodian_df.loc[index, "actual_cash"] += 100

# Status mismatches
for index in eligible[8:12]:
    new_custodian_df.loc[index, "custodian_status"] = "Failed"

# --------------------------------------------------
# 8. COMBINE CUSTODIAN RECORDS
# --------------------------------------------------

all_custodian = pd.concat(
    [original_custodian, new_custodian_df],
    ignore_index=True
)

# --------------------------------------------------
# 9. CHECK DATA INTEGRITY
# --------------------------------------------------

if len(all_trades) != 500:
    raise RuntimeError("Expected exactly 500 trades.")

if all_trades["trade_id"].duplicated().any():
    raise RuntimeError("Duplicate trade IDs detected.")

if len(all_custodian) != 500:
    raise RuntimeError("Expected exactly 500 custodian records.")

if all_custodian["trade_id"].duplicated().any():
    raise RuntimeError("Duplicate custodian trade IDs detected.")

# --------------------------------------------------
# 10. SAVE DATASETS
# --------------------------------------------------

all_trades.to_csv("trades.csv", index=False)
all_custodian.to_csv("custodian_statement.csv", index=False)

# --------------------------------------------------
# 11. DISPLAY SUMMARY
# --------------------------------------------------

all_trades["trade_date"] = pd.to_datetime(
    all_trades["trade_date"]
)

print("\nDATA GENERATION COMPLETED")
print("--------------------------------")
print("Original trades:", len(trades))
print("New trades:", len(new_trades_df))
print("Total trades:", len(all_trades))
print("Custodian records:", len(all_custodian))
print("Intentional validation errors:", len(invalid_ids))

print("\nTRADES PER MONTH:")

print(
    all_trades.groupby(
        all_trades["trade_date"].dt.month
    ).size()
)

print("\nFiles successfully updated!")

