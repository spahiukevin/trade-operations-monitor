
from pathlib import Path
import subprocess
import sys

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent

# Pipeline steps
steps = [
    ("Load Trades into PostgreSQL", "load_trades.py"),
    ("Trade Validation", "main.py"),
    ("Settlement Processing", "settlement.py"),
    ("Exception Management", "exceptions.py"),
    ("Reconciliation", "reconciliation.py"),
]

print("\n========================================")
print("   TRADE OPERATIONS PIPELINE")
print("========================================")

# Execute each step in the correct order
for step_name, script_name in steps:

    print(f"\nStarting: {step_name}")
    print("----------------------------------------")

    subprocess.run(
        [sys.executable, str(PROJECT_DIR / script_name)],
        cwd=PROJECT_DIR,
        check=True
    )

    print(f"Completed: {step_name}")

print("\n========================================")
print("PIPELINE COMPLETED SUCCESSFULLY")
print("========================================")
