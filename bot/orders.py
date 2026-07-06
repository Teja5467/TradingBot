from .client import client
from .logging_config import logger


def place_market(symbol, side, quantity):

    logger.info("Market Order")

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )

    logger.info(order)

    return order


def place_limit(symbol, side, quantity, price):

    logger.info("Limit Order")

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )

    logger.info(order)

    return order