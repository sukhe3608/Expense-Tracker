from datetime import datetime
    
def validate_amount(amount):
    try:
        value = float(amount)
        if value <= 0:
            raise ValueError("Amount must be positive.")
        return value
    except ValueError:
        raise ValueError("Invalid amount format. Enter a positive value.")
        return None

def validate_date(date_str):
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return date_str
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")
        return None