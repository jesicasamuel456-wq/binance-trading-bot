from bot.client import get_client
from bot.logging_config import logger

client = get_client()

def place_order(symbol, side, order_type, quantity, price=None):

    try:
        logger.info(
            f"Placing order: {symbol} {side} {order_type} qty={quantity} price={price}"
        )

        params = {
            "symbol": symbol.upper(),
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = client.futures_create_order(**params)

        logger.info(f"Order response: {response}")

        return response

    except Exception as e:
        logger.error(f"Order failed: {str(e)}")
        raise