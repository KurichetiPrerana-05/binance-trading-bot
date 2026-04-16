import logging


def validate_input(symbol, side, order_type, quantity, price=None, stop_price=None):
    try:
        symbol = symbol.upper()
        side = side.upper()
        order_type = order_type.upper()

        if not symbol.endswith("USDT"):
            raise ValueError("Symbol must be a USDT pair (e.g., BTCUSDT)")

        if side not in ["BUY", "SELL"]:
            raise ValueError("Side must be BUY or SELL")

        if order_type not in ["MARKET", "LIMIT", "STOP_LIMIT"]:
            raise ValueError("Order type must be MARKET, LIMIT, or STOP_LIMIT")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        # LIMIT validation
        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price required for LIMIT order")
            if price <= 0:
                raise ValueError("Price must be positive")

        # STOP-LIMIT validation
        if order_type == "STOP_LIMIT":
            if price is None or stop_price is None:
                raise ValueError("STOP_LIMIT requires price and stop_price")
            if price <= 0 or stop_price <= 0:
                raise ValueError("Price and Stop Price must be positive")

        logging.info("Validation successful")

    except Exception as e:
        logging.error(f"Validation error: {e}")
        raise