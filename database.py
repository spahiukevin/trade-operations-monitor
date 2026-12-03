import os
import psycopg2
import pandas as pd


def get_connection():
    database_url = os.environ.get("DATABASE_URL")

    if not database_url:
        try:
            import streamlit as st
            database_url = st.secrets.get("DATABASE_URL")
        except Exception:
            database_url = None

    if database_url:
        return psycopg2.connect(
            database_url,
            sslmode="require",
            options="-c search_path=public"
    )

    return psycopg2.connect(
        database="trade_operations",
        user="kevinspahiu",
        host="localhost",
        port="5432"
    )

def get_all_trades():

    connection = get_connection()

    try:
        trades = pd.read_sql(
            "SELECT * FROM trades",
            connection
        )

        return trades

    finally:
        connection.close()


if __name__ == "__main__":

    try:
        trades = get_all_trades()

        print("Successfully connected to PostgreSQL!")

        print("\nTRADES RETRIEVED FROM POSTGRESQL")

        print(trades.head())

        print("\nTOTAL TRADES:", len(trades))

    except Exception as error:
        print("Database connection failed:", error)

def get_settlement_results():

    connection = get_connection()

    try:
        settlements = pd.read_sql(
            "SELECT * FROM settlement_results",
            connection
        )

        return settlements

    finally:
        connection.close()

def get_exceptions():

    connection = get_connection()

    try:
        exceptions = pd.read_sql(
            "SELECT * FROM exceptions",
            connection
        )

        return exceptions

    finally:
        connection.close()

def get_reconciliation_results():

    connection = get_connection()

    try:
        reconciliation = pd.read_sql(
            "SELECT * FROM reconciliation_results",
            connection
        )

        return reconciliation

    finally:
        connection.close()

def save_settlement_results(settlements):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        records = [
            (
                str(row["trade_id"]),
                str(row["side"]),
                float(row["amount"]),
                str(row["settlement_status"]),
                str(row["failure_reason"])
            )
            for _, row in settlements.iterrows()
        ]

        cursor.executemany("""
            INSERT INTO settlement_results (
                trade_id,
                side,
                amount,
                settlement_status,
                failure_reason
            )
            VALUES (%s, %s, %s, %s, %s)

            ON CONFLICT (trade_id)
            DO UPDATE SET
                side = EXCLUDED.side,
                amount = EXCLUDED.amount,
                settlement_status = EXCLUDED.settlement_status,
                failure_reason = EXCLUDED.failure_reason;
        """, records)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

def save_exceptions(exceptions):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        records = [
            (
                str(row["trade_id"]),
                str(row["status"]),
                str(row["reason"]),
                float(row["amount"]),
                str(row["suggested_action"])
            )
            for _, row in exceptions.iterrows()
        ]

        cursor.executemany("""
            INSERT INTO exceptions (
                trade_id,
                status,
                reason,
                amount,
                suggested_action
            )
            VALUES (%s, %s, %s, %s, %s)

            ON CONFLICT (trade_id)
            DO UPDATE SET
                status = EXCLUDED.status,
                reason = EXCLUDED.reason,
                amount = EXCLUDED.amount,
                suggested_action = EXCLUDED.suggested_action;
        """, records)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

def save_reconciliation_results(reconciliation):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        records = [
            (
                str(row["trade_id"]),
                str(row["reconciliation_status"]),
                str(row["reason"])
            )
            for _, row in reconciliation.iterrows()
        ]

        cursor.executemany("""
            INSERT INTO reconciliation_results (
                trade_id,
                reconciliation_status,
                reason
            )
            VALUES (%s, %s, %s)

            ON CONFLICT (trade_id)
            DO UPDATE SET
                reconciliation_status = EXCLUDED.reconciliation_status,
                reason = EXCLUDED.reason;
        """, records)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def save_trades(trades):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        records = [
            (
                str(row["trade_id"]),
                str(row["isin"]),
                str(row["instrument_name"]),
                str(row["asset_class"]),
                str(row["side"]),
                int(row["quantity"]),
                float(row["price"]),
                str(row["currency"]),
                str(row["counterparty"]),
                row["trade_date"],
                row["settlement_date"],
                str(row["status"])
            )
            for _, row in trades.iterrows()
        ]

        cursor.executemany("""
            INSERT INTO trades (
                trade_id, isin, instrument_name, asset_class,
                side, quantity, price, currency, counterparty,
                trade_date, settlement_date, status
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (trade_id)
            DO UPDATE SET
                isin = EXCLUDED.isin,
                instrument_name = EXCLUDED.instrument_name,
                asset_class = EXCLUDED.asset_class,
                side = EXCLUDED.side,
                quantity = EXCLUDED.quantity,
                price = EXCLUDED.price,
                currency = EXCLUDED.currency,
                counterparty = EXCLUDED.counterparty,
                trade_date = EXCLUDED.trade_date,
                settlement_date = EXCLUDED.settlement_date,
                status = EXCLUDED.status;
        """, records)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
