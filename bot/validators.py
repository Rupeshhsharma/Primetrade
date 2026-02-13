# Input validation

def validate_pair(pair):
    """
    Validates the trading pair format.
    """
    if not isinstance(pair, str):
        return False
    if len(pair) < 6: # e.g. BTCUSD is 6 chars
        return False
    if not pair.isalnum():
        return False
    return True

def validate_quantity(quantity):
    """
    Validates that the quantity is a positive number.
    """
    try:
        q = float(quantity)
        if q <= 0:
            return False
        return True
    except ValueError:
        return False

def validate_price(price):
    """
    Validates that the price is a positive number.
    """
    try:
        p = float(price)
        if p <= 0:
            return False
        return True
    except ValueError:
        return False

