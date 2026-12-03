
import pandas as pd
from database import save_trades

# Load trades from CSV
trades = pd.read_csv("trades.csv")

print("TRADES LOADED FROM CSV:", len(trades))

# Save trades to PostgreSQL
save_trades(trades)

print("Successfully imported trades into PostgreSQL!")
print("TOTAL TRADES IMPORTED:", len(trades))
