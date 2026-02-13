from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
import logging

logger = logging.getLogger(__name__)

class BinanceClient:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret, testnet=testnet)
        logger.info("Initialized Binance Client (Testnet=%s)", testnet)

    def get_futures_account_info(self):
        try:
            return self.client.futures_account()
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.error(f"Error fetching account info: {e}")
            raise

    def get_open_orders(self, symbol=None):
        try:
            return self.client.futures_get_open_orders(symbol=symbol)
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.error(f"Error fetching open orders: {e}")
            raise

