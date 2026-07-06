import argparse

from bot.orders import place_market, place_limit
from bot.validators import validate

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

validate(
    args.symbol,
    args.side,
    args.type,
    args.quantity,
    args.price
)

try:

    if args.type == "MARKET":

        response = place_market(
            args.symbol,
            args.side,
            args.quantity
        )

    else:

        response = place_limit(
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )

    print("\nOrder Successful\n")

    print("Order ID :", response["orderId"])
    print("Status   :", response["status"])
    print("Executed :", response["executedQty"])

except Exception as e:

    print("Error:", e)