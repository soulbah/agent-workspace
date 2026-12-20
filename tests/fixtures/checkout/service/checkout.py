"""Synthetic checkout total in integer cents."""


def total(subtotal, discount, shipping):
    if min(subtotal, discount, shipping) < 0:
        raise ValueError("Amounts must be non-negative")
    return subtotal - discount + shipping
