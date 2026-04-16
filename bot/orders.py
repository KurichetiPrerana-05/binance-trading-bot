import logging
import time


def get_current_price(client, symbol):
    try:
        ticker = client.futures_symbol_ticker(symbol=symbol)
        return float(ticker['price'])
    except Exception as e:
        logging.error(f"Error fetching price: {e}")
        return None


def place_order(client, symbol, side, order_type, quantity, price=None, stop_price=None):
    try:
        logging.info(f"Placing order: {symbol} {side} {order_type}")

        current_price = get_current_price(client, symbol)
        if current_price:
            print(f"\n📈 Current Market Price: {current_price}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )

        elif order_type == "STOP_LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )

        else:
            raise ValueError("Invalid order type")

        logging.info(f"Order response: {order}")
        return order

    except Exception as e:
        logging.error(f"Order error: {e}")
        raise


def check_order_status(client, symbol, order_id, retries=3, delay=2):
    try:
        last_order = None

        for i in range(retries):
            time.sleep(delay)

            order = client.futures_get_order(
                symbol=symbol,
                orderId=order_id
            )

            logging.info(f"Status check {i+1}: {order}")
            last_order = order

            if order.get("status") == "FILLED":
                return order

        return last_order

    except Exception as e:
        logging.error(f"Status check error: {e}")
        raise