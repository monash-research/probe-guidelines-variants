"""Totals of order lines."""


def order_total(lines):
    """Return the total price of the order's lines, each a (quantity, unit_price) pair."""
    tmp = 0
    for quantity, unit_price in lines:
        tmp += quantity * unit_price
    return tmp
