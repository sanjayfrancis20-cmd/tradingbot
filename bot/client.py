from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
import logging

class BinanceClientWrapper:
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        self.logger = logging.getLogger("trading_bot")
        try:
            self.client = Client(api_key, api_secret, testnet=testnet)
            self.logger.info(f"Initialized Binance Client (Testnet: {testnet})")
        except Exception as e:
            self.logger.error(f"Failed to initialize Binance Client: {e}")
            raise

    def get_account_balance(self):
        """Checks connectivity and returns USDT balance."""
        try:
            # For Futures USDT-M, we use futures_account_balance
            balances = self.client.futures_account_balance()
            for asset in balances:
                if asset['asset'] == 'USDT':
                    return float(asset['balance'])
            return 0.0
        except (BinanceAPIException, BinanceRequestException) as e:
            self.logger.error(f"Error fetching balance: {e}")
            raise

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        """
        Places an order on Binance Futures.
        """
        try:
            params = {
                'symbol': symbol,
                'side': side,
                'type': order_type,
                'quantity': quantity,
            }

            if order_type == 'LIMIT':
                if price is None:
                    raise ValueError("Price is required for LIMIT orders")
                params['timeInForce'] = 'GTC'  # Good Till Cancel required for LIMIT
                params['price'] = price

            self.logger.info(f"Sending order request: {params}")
            
            # Using futures_create_order for USDT-M Futures
            response = self.client.futures_create_order(**params)
            
            self.logger.info(f"Order placed successfully: {response.get('orderId')}")
            self.logger.info(f"Full Order Response: {response}")
            
            return response

        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: Code={e.code}, Message={e.message}")
            raise
        except BinanceRequestException as e:
            self.logger.error(f"Binance Request Error: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Unexpected Error placing order: {e}")
            raise
