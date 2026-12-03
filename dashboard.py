
import streamlit as st
import pandas as pd

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Securities Operations Monitor",
    page_icon="📊",
    layout="wide"
)

# LOAD DATA
from database import get_all_trades, get_settlement_results, get_exceptions, get_reconciliation_results
trades = get_all_trades()
settlements = get_settlement_results()
exceptions = get_exceptions()
reconciliation = get_reconciliation_results()

# HEADER
st.title("Securities Trade Operations Monitor")
st.caption("Trade Processing | Settlement Monitoring | Reconciliation")

st.divider()

# KPI CALCULATIONS
total_trades = len(trades)
settled = (settlements["settlement_status"] == "Settled").sum()
failed = (settlements["settlement_status"] == "Failed").sum()
rejected = (settlements["settlement_status"] == "Rejected").sum()

matched = (reconciliation["reconciliation_status"] == "MATCHED").sum()
issues = total_trades - matched

# KPI DASHBOARD
st.subheader("Operations Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Trades", total_trades)
col2.metric("Settled", settled)
col3.metric("Failed", failed)
col4.metric("Rejected", rejected)
col5.metric("Reconciliation Issues", issues)

st.divider()

# CHARTS
st.subheader("Operations Analytics")

chart1, chart2 = st.columns(2)

with chart1:
    st.write("Settlement Status Distribution")

    settlement_counts = settlements["settlement_status"].value_counts()

    st.bar_chart(settlement_counts)

with chart2:
    st.write("Reconciliation Results")

    reconciliation_counts = reconciliation[
        "reconciliation_status"
    ].value_counts()

    st.bar_chart(reconciliation_counts)

st.divider()


# TRADE FILTERS
st.subheader("Trade Filters")

filter_col1, filter_col2 = st.columns(2)

with filter_col1:
    selected_status = st.selectbox(
        "Filter by Trade Status",
        ["All"] + sorted(trades["status"].dropna().unique().tolist())
    )

with filter_col2:
    selected_asset = st.selectbox(
        "Filter by Asset Class",
        ["All"] + sorted(trades["asset_class"].dropna().unique().tolist())
    )

filtered_trades = trades.copy()

if selected_status != "All":
    filtered_trades = filtered_trades[
        filtered_trades["status"] == selected_status
    ]

if selected_asset != "All":
    filtered_trades = filtered_trades[
        filtered_trades["asset_class"] == selected_asset
    ]

# TRADE SEARCH
st.subheader("Trade Register")

search = st.text_input(
    "Search trades",
    placeholder="Enter Trade ID, instrument, counterparty or ISIN..."
)

if search:

    search_columns = [
        "trade_id",
        "instrument_name",
        "counterparty",
        "isin"
    ]

    mask = filtered_trades[search_columns].apply(
        lambda column: column.astype(str).str.contains(
            search, case=False, na=False
        )
    ).any(axis=1)

    filtered_trades = filtered_trades[mask]

st.write(f"Trades found: {len(filtered_trades)}")

st.dataframe(
    filtered_trades,
    use_container_width=True,
    hide_index=True
)


# SETTLEMENT MONITORING
st.subheader("Settlement Monitoring")

st.dataframe(settlements, use_container_width=True)

st.divider()

# EXCEPTION MANAGEMENT
st.subheader("Exception Management")

st.dataframe(exceptions, use_container_width=True)

st.divider()


# RECONCILIATION
st.subheader("Reconciliation Report")

status_filter = st.selectbox(
    "Filter by reconciliation status",
    [
        "All",
        "MATCHED",
        "STATUS MISMATCH",
        "CASH MISMATCH",
        "QUANTITY MISMATCH"
    ]
)

filtered_reconciliation = reconciliation.copy()

if status_filter != "All":
    filtered_reconciliation = filtered_reconciliation[
        filtered_reconciliation["reconciliation_status"] == status_filter
    ]


def highlight_reconciliation(row):

    if row["reconciliation_status"] == "MATCHED":
        color = "background-color: #e8f3ec; color: #174d2b"
    else:
        color = "background-color: #fff0ed; color: #842b24"

    return [color] * len(row)


styled_reconciliation = filtered_reconciliation.style.apply(
    highlight_reconciliation,
    axis=1
)

st.dataframe(
    styled_reconciliation,
    use_container_width=True,
    hide_index=True
)


# FOOTER
st.divider()
st.caption("Independent Educational Simulation | Synthetic Trade Data")
