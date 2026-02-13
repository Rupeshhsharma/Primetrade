import argparse
import os
import sys
from dotenv import load_dotenv
from bot.logging_config import setup_logging
from bot.client import BinanceClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_pair, validate_quantity, validate_price

# Load environment variables from .env file
load_dotenv()

# Setup logging
try:
    logger = setup_logging()
except Exception as e:
    print(f"Failed to setup logging: {e}")
    sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Trading Bot CLI (Binance Futures Testnet)")
    parser.add_argument('--action', type=str, required=True, choices=['buy', 'sell'], help='Action to perform (buy or sell)')
    parser.add_argument('--pair', type=str, required=True, help='Trading pair (e.g., BTCUSDT)')
    parser.add_argument('--quantity', type=float, required=True, help='Quantity to trade')
    parser.add_argument('--order_type', type=str, default='market', choices=['market', 'limit'], help='Order type (market or limit)')
    parser.add_argument('--price', type=str, help='Price for limit orders')
    
    args = parser.parse_args()
    
    # 1. Validation
    if not validate_pair(args.pair):
        logger.error(f"Invalid pair: {args.pair}")
        sys.exit(1)
    
    # Normalize pair to uppercase
    trading_pair = args.pair.upper()
        
    if not validate_quantity(args.quantity):

        logger.error(f"Invalid quantity: {args.quantity}")
        sys.exit(1)

    if args.order_type == 'limit':
        if not args.price:
            logger.error("Price is required for limit orders")
            sys.exit(1)
        if not validate_price(args.price):
            logger.error(f"Invalid price: {args.price}")
            sys.exit(1)


    # 2. Setup Client
    api_key = os.getenv('BINANCE_TESTNET_API_KEY')
    api_secret = os.getenv('BINANCE_TESTNET_API_SECRET')
    
    if not api_key or not api_secret:
        logger.error("API credentials not found. Please set BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET in .env file")
        sys.exit(1)

    try:
        client = BinanceClient(api_key=api_key, api_secret=api_secret, testnet=True)
        
        # Optional: Print account balance for verification
        # info = client.get_futures_account_info()
        # logger.info("Account connected.")

    except Exception as e:
        logger.error(f"Failed to initialize client: {e}")
        sys.exit(1)

    # 3. Execute Order
    order_response = None
    if args.order_type == 'market':
        print(f"Sending MARKET {args.action.upper()} order for {args.quantity} {trading_pair}...")
        order_response = place_market_order(client, trading_pair, args.action, args.quantity)
    elif args.order_type == 'limit':
        print(f"Sending LIMIT {args.action.upper()} order for {args.quantity} {trading_pair} at {args.price}...")
        order_response = place_limit_order(client, trading_pair, args.action, args.quantity, args.price)

    if order_response and 'orderId' in order_response:
        print("\n--- Order Executed Successfully ---")
        print(f"Order ID:      {order_response.get('orderId')}")
        print(f"Status:        {order_response.get('status')}")
        print(f"Executed Qty:  {order_response.get('executedQty', 'N/A')}")
        print(f"Avg Price:     {order_response.get('avgPrice', 'N/A')}")
        print("-----------------------------------")
    else:
        print("\n--- Order Failed ---")
        if order_response and 'error' in order_response:
            print(f"Reason: {order_response['error']}")
        else:
            print("Check logs for details.")
        sys.exit(1)

if __name__ == "__main__":
    main()

