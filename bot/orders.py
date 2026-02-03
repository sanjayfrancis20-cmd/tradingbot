from bot.client import BinanceClientWrapper
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
import logging

def execute_order(api_key: str, api_secret: str, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """
    Validates input and places an order.
    """
    logger = logging.getLogger("trading_bot")
    
    # 1. Validation
    try:
        clean_symbol = validate_symbol(symbol)
        clean_side = validate_side(side)
        clean_type = validate_order_type(order_type)
        clean_qty = validate_quantity(quantity)
        clean_price = validate_price(price, clean_type)
    except ValueError as e:
        logger.error(f"Validation Error: {e}")
        return {"status": "error", "message": str(e)}

    # 2. Client Initialization
    try:
        client = BinanceClientWrapper(api_key, api_secret, testnet=True)
    except Exception as e:
        return {"status": "error", "message": "Failed to connect to Binance API."}

    # 3. Place Order
    try:
        response = client.place_order(
            symbol=clean_symbol,
            side=clean_side,
            order_type=clean_type,
            quantity=clean_qty,
            price=clean_price
        )
        return {"status": "success", "data": response}
    except Exception as e:
        return {"status": "error", "message": str(e)}
