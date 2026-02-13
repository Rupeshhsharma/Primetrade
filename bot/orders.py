from binance.enums import SIDE_BUY, SIDE_SELL, ORDER_TYPE_MARKET, ORDER_TYPE_LIMIT, TIME_IN_FORCE_GTC
from binance.exceptions import BinanceAPIException, BinanceRequestException
import logging

logger = logging.getLogger(__name__)

def place_market_order(client, symbol, side, quantity):
    try:
        logger.info(f"Placing market {side} order for {quantity} of {symbol}")
        
        # Determine side enum
        order_side = SIDE_BUY if side.upper() == 'BUY' else SIDE_SELL
        
        order = client.client.futures_create_order(
            symbol=symbol,
            side=order_side,
            type=ORDER_TYPE_MARKET,
            quantity=quantity
        )
        logger.info(f"Market order placed successfully: {order['orderId']}")
        return order
    except (BinanceAPIException, BinanceRequestException) as e:
        logger.error(f"Failed to place market order: {e}")
        # Return structured error for CLI to display info if possible
        return {"error": str(e)}

def place_limit_order(client, symbol, side, quantity, price):
    try:
        logger.info(f"Placing limit {side} order for {quantity} of {symbol} at {price}")
        
        order_side = SIDE_BUY if side.upper() == 'BUY' else SIDE_SELL

        order = client.client.futures_create_order(
            symbol=symbol,
            side=order_side,
            type=ORDER_TYPE_LIMIT,
            timeInForce=TIME_IN_FORCE_GTC,
            quantity=quantity,
            price=price
        )
        logger.info(f"Limit order placed successfully: {order['orderId']}")
        return order
    except (BinanceAPIException, BinanceRequestException) as e:
        logger.error(f"Failed to place limit order: {e}")
        return {"error": str(e)}

