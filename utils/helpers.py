def parse_price(text):
    """Turn a price text like 'Rs. 400' or 'Rs. 1,299' into the number 400 or 1299."""
    digits = "".join(character for character in text if character.isdigit())
    return int(digits)