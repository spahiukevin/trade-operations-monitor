def check_reconciliation(
    internal_status,
    custodian_status,
    internal_cash,
    actual_cash,
    expected_quantity,
    actual_quantity
):

    if internal_status != custodian_status:
        return "STATUS MISMATCH"

    elif internal_status == "Settled" and abs(
        internal_cash - actual_cash
    ) > 0.01:
        return "CASH MISMATCH"

    elif internal_status == "Settled" and (
        expected_quantity != actual_quantity
    ):
        return "QUANTITY MISMATCH"

    else:
        return "MATCHED"
