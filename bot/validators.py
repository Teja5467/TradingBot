def validate(symbol, side, order_type, quantity, price):

    if side not in ["BUY", "SELL"]:
        raise ValueError("Invalid Side")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Invalid Order Type")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price required")

        if price <= 0:
            raise ValueError("Price must be greater than zero")