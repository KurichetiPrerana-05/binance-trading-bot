import argparse


def parse_args():
    parser = argparse.ArgumentParser(description="🚀 Binance Trading Bot")

    parser.add_argument("--symbol")
    parser.add_argument("--side", choices=["BUY", "SELL"])
    parser.add_argument("--type", choices=["MARKET", "LIMIT", "STOP_LIMIT"])
    parser.add_argument("--quantity", type=float)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)

    args = parser.parse_args()

    # Interactive fallback
    if not args.symbol:
        args.symbol = input("Enter symbol (BTCUSDT): ")

    if not args.side:
        args.side = input("Enter side (BUY/SELL): ").upper()

    if not args.type:
        args.type = input("Enter type (MARKET/LIMIT/STOP_LIMIT): ").upper()

    if not args.quantity:
        args.quantity = float(input("Enter quantity: "))

    if args.type in ["LIMIT", "STOP_LIMIT"] and not args.price:
        args.price = float(input("Enter price: "))

    if args.type == "STOP_LIMIT" and not args.stop_price:
        args.stop_price = float(input("Enter stop price: "))

    return args