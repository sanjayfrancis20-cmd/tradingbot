from typing import Optional

def validate_symbol(symbol: str) -> str:
    """Valiates that the symbol is a non-empty string and ends with USDT."""
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string.")
    
    symbol_upper = symbol.upper()
    if not symbol_upper.endswith("USDT"):
        raise ValueError("Only USDT-M pairs are supported (must end with 'USDT').")
        
    return symbol_upper

def validate_side(side: str) -> str:
    """Validates that the side is either BUY or SELL."""
    side_upper = side.upper()
    if side_upper not in ["BUY", "SELL"]:
        raise ValueError("Side must be 'BUY' or 'SELL'.")
    return side_upper

def validate_order_type(order_type: str) -> str:
    """Validates that the order type is either MARKET or LIMIT."""
    type_upper = order_type.upper()
    if type_upper not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be 'MARKET' or 'LIMIT'.")
    return type_upper

def validate_quantity(quantity: float) -> float:
    """Validates that the quantity is a positive number."""
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return quantity

def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    """Validates that price is provided and positive for LIMIT orders."""
    if order_type.upper() == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Price must be greater than 0 for LIMIT orders.")
    return price
