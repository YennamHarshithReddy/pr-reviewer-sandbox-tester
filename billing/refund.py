from billing.charge import charge


def refund(amount, currency="USD"):
    result = charge(amount, currency)
    result["status"] = "refunded"
    return result