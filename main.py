from bot.client import get_client
from bot.orders import place_order, check_order_status
from bot.validators import validate_input
from bot.logging_config import setup_logger
from bot.cli import parse_args

import logging


def main():
    setup_logger()
    args = parse_args()

    try:
        print("\n📥 ORDER REQUEST")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")
        print(f"Price    : {args.price}")
        print(f"StopPrice: {args.stop_price}")

        validate_input(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price,
            args.stop_price
        )

        client = get_client()

        order = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price,
            args.stop_price
        )

        print("\n📦 INITIAL RESPONSE:")
        print(order)

        order_id = order.get("orderId")

        updated_order = check_order_status(
            client,
            args.symbol,
            order_id
        )

        print("\n🔄 UPDATED STATUS:")
        print(updated_order)

        status = updated_order.get("status")
        executed_qty = updated_order.get("executedQty")
        avg_price = updated_order.get("avgPrice", "N/A")

        print("\n📊 FINAL RESULT")

        if status == "FILLED":
            print("🎯 Order executed successfully!")
        else:
            print("⏳ Order placed but not filled yet")

        print(f"Order ID      : {order_id}")
        print(f"Status        : {status}")
        print(f"Executed Qty  : {executed_qty}")
        print(f"Average Price : {avg_price}")

        logging.info(f"Final order: {updated_order}")

    except Exception as e:
        print("\n❌ ERROR:", str(e))
        logging.error(str(e))


if __name__ == "__main__":
    main()