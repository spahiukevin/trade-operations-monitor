# Securities Trade Operations & Settlement Monitor

A Python-based trade operations monitoring system designed to simulate securities trade processing, settlement, exception management, and reconciliation workflows.

## Project Overview

This project simulates a securities operations environment in which trade transactions are validated, processed through settlement, monitored for exceptions, and reconciled against custodian records.

The system processes **500 synthetic trade transactions** across three months and provides operational insights through an interactive Streamlit dashboard.

## Key Features

- **Trade Validation:** Identifies invalid trades based on quantity, price, and settlement date rules.
- **Settlement Processing:** Simulates BUY and SELL transactions, cash availability, and securities balances.
- **Exception Management:** Identifies failed and rejected transactions and records suggested actions.
- **Reconciliation:** Compares internal settlement records against custodian statements to identify discrepancies.
- **Database Integration:** Stores trade, settlement, exception, and reconciliation data in PostgreSQL.
- **Automated Pipeline:** Executes all processing stages through a single Python script.
- **Interactive Dashboard:** Displays operational KPIs, trade information, settlement results, and reconciliation issues.
- **Automated Testing:** Uses pytest to verify core business logic and database operations.

## Dashboard Preview

### Operations Overview & Analytics

The dashboard provides an overview of trade volumes, settlement outcomes, and reconciliation discrepancies.

![Operations Overview](screenshots/dashboard-overview.png)

### Trade Register

The trade register provides searchable trade records with filters for trade status and asset class.

![Trade Register](screenshots/trade-register.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Pandas | Data processing and analysis |
| PostgreSQL | Relational database |
| psycopg2 | Python–PostgreSQL integration |
| Streamlit | Interactive dashboard |
| pytest | Automated testing |

## Technical Skills Demonstrated

### Programming & Data Processing
- Python programming and modular application design
- Data manipulation and analysis using Pandas
- CSV data ingestion and processing
- Automated data validation and quality checks

### Securities Operations
- Trade lifecycle processing
- BUY and SELL transaction handling
- Settlement status monitoring
- Cash and securities balance simulation
- Failed and rejected trade identification
- Exception management and operational follow-up
- Custodian reconciliation
- Identification of cash, quantity, and status discrepancies

### Database & Data Management
- PostgreSQL database design and integration
- SQL queries and relational data management
- Python database connectivity using psycopg2
- Data persistence and database operations

### Testing & Automation
- Automated testing with pytest
- Unit testing of business logic
- Automated processing pipeline
- Reproducible synthetic dataset generation

### Reporting & Visualization
- Interactive dashboards using Streamlit
- Operational KPI monitoring
- Data visualization and reconciliation reporting

## System Architecture

```text
Trade Data (CSV)
      |
      v
Trade Validation
      |
      v
Settlement Processing
      |
      v
Exception Management
      |
      v
Reconciliation
      |
      v
PostgreSQL Database
      |
      v
Streamlit Dashboard
```

## Project Structure

```text
trade-operations-monitor/
│
├── trades.csv
├── custodian_statement.csv
│
├── main.py
├── validation.py
├── settlement.py
├── settlement_logic.py
├── exceptions.py
├── reconciliation.py
├── database.py
├── load_trades.py
├── run_pipeline.py
├── generate_trades.py
├── dashboard.py
│
├── test_validation.py
├── test_settlement.py
├── test_reconciliation.py
├── test_database.py
│
├── validation_report.csv
├── settlement_report.csv
├── exceptions_report.csv
├── reconciliation_report.csv
│
└── README.md
```

## Database Design

The PostgreSQL database contains four main tables:

- `trades` — original trade information.
- `settlement_results` — settlement outcomes.
- `exceptions` — failed and rejected transactions.
- `reconciliation_results` — reconciliation results and discrepancies.

## Processing Results

The current simulation processes 500 synthetic trades.

| Metric | Result |
|---|---:|
| Total Trades | 500 |
| Settled | 483 |
| Failed | 2 |
| Rejected | 15 |
| Matched Reconciliations | 483 |
| Reconciliation Issues | 17 |

Reconciliation issues include cash, quantity, and settlement status mismatches.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd trade-operations-monitor
```

### 2. Install dependencies

```bash
python3 -m pip install pandas streamlit psycopg2-binary pytest
```

### 3. Configure PostgreSQL

Create a PostgreSQL database named:

```sql
CREATE DATABASE trade_operations;
```

Configure the database connection in `database.py` according to your local PostgreSQL setup.

### 4. Run the processing pipeline

```bash
python3 run_pipeline.py
```

### 5. Launch the dashboard

```bash
python3 -m streamlit run dashboard.py
```

Open the following address in your browser:

```text
http://localhost:8501
```

## Automated Testing

Run the test suite with:

```bash
python3 -m pytest -v
```

Current test results:

**16 tests passed.**

## Important Notes

This project is an educational simulation using synthetic trade and custodian data. Settlement rules, balances, and reconciliation scenarios are simplified and are not intended to represent a production banking or custody platform.

## Author

Developed as a personal portfolio project to demonstrate practical skills in Python, SQL, PostgreSQL, data processing, and securities trade operations.