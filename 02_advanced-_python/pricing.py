# pricing.py
# This module contains reusable pricing functions that can be imported into other Python files.

def calculate_order_total(order):
    return order["quantity"] * order["unit_price"]


def apply_discount(amount, discount_percentage):
    return amount - (amount * discount_percentage / 100)


def calculate_discount(price, discount_percentage):
    return price - (price * discount_percentage / 100)


def calculate_tax(price, tax_percentage):
    return price * tax_percentage / 100