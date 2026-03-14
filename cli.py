import argparse
import logging

from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_side, validate_type
import bot.logging_config

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price")

args = parser.parse_args()

try:

    validate_side(args.side)
    validate_type(args.type)

    print("\nOrder Summary")
    print("Symbol:", args.symbol)
    print("Side:", args.side)
    print("Type:", args.type)
    print("Quantity:", args.quantity)

    logging.info(f"Order Request: {args}")

    if args.type == "MARKET":

        order = place_market_order(
            args.symbol,
            args.side,
            args.quantity
        )

    else:

        if not args.price:
            raise ValueError("Price required for LIMIT order")

        order = place_limit_order(
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )

    print("\nOrder Response")
    print("OrderId:", order["orderId"])
    print("Status:", order["status"])
    print("Executed Qty:", order["executedQty"])

    logging.info(f"Order Response: {order}")

    print("\nOrder placed successfully!")

except Exception as e:

    logging.error(str(e))
    print("Error:", e)