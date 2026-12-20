"""Synthetic checkout total in integer cents."""


def total(subtotal, discount, shipping):
    if any(type(amount) is not int for amount in (subtotal, discount, shipping)):
        raise TypeError("Amounts must be integer cents")
    if min(subtotal, discount, shipping) < 0:
        raise ValueError("Amounts must be non-negative")
    return subtotal - discount + shipping
