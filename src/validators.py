"""Input validation utilities."""

import re


def is_valid_email(email):
    """Check if a string is a valid email address."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url):
    """Check if a string is a valid URL."""
    pattern = r"^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_valid_ip(ip):
    """Check if a string is a valid IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_valid_phone(phone):
    """Check if a string is a valid US phone number."""
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    pattern = r"^(\+1)?[2-9]\d{9}$"
    return bool(re.match(pattern, cleaned))


def is_strong_password(password):
    """Check if a password meets strength requirements."""
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_date(date_str, fmt="%Y-%m-%d"):
    """Check if a string is a valid date in the given format."""
    from datetime import datetime

    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False


def is_valid_credit_card(number):
    """Validate a credit card number using the Luhn algorithm."""
    digits = re.sub(r"\D", "", number)
    if len(digits) < 13 or len(digits) > 19:
        return False
    total = 0
    reverse_digits = digits[::-1]
    for i, d in enumerate(reverse_digits):
        n = int(d)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def is_valid_hex_color(color):
    """Check if a string is a valid hex color code."""
    pattern = r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$"
    return bool(re.match(pattern, color))
