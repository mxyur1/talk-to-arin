"""The order desk. The AI will call these functions as tools in week 2.

Money is always whole pence (6000 means 60 pounds), never a float.
"""

import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).parent.parent


def connect(path=":memory:"):
    """Open the database and create the table if needed. (Done for you.)"""
    db = sqlite3.connect(path, check_same_thread=False)
    db.row_factory = sqlite3.Row  # lets you write row["status"]
    db.executescript((ROOT / "schema.sql").read_text(encoding="utf-8"))
    return db


def load_products():
    """Return the price list as a dict. (Done for you.)"""
    return json.loads((ROOT / "data" / "products.json").read_text(encoding="utf-8"))


def price_of(product):
    """Return the price in pence. Raise ValueError for an unknown product."""
    products = load_products()
    if product not in products:
        raise ValueError(f"Unknown product: {product}")
    return products[product]["price_pence"]


def create_order(db, customer, product, brief):
    """Save a new order and return its id. Look the price up with price_of.

    Use ? placeholders in the SQL. Never build SQL with f-strings.
    Remember db.commit().
    """
    price = price_of(product)
    cursor = db.execute(
        "INSERT INTO orders (customer, product, price_pence, brief) VALUES (?, ?, ?, ?)",
        (customer, product, price, brief)
    )
    db.commit()
    return cursor.lastrowid 


def get_order(db, order_id, customer):
    """Return the order as a dict, or None.

    Also return None when the order belongs to someone else, so nobody can
    find out that another customer's order exists.
    """
    row = db.execute(
        "SELECT * FROM orders WHERE id = ? AND customer = ?",
        (order_id, customer),
    ).fetchone()
    if row is None:
        return None
    return dict(row)  


def refund_percent(status):
    """Return 100 for booked, 50 for storyboard_approved, 0 for delivered.

    Raise ValueError for anything else. See data/policy.md.
    """
    if status == "booked":
        return 100
    elif status == "storyboard_approved":
        return 50
    elif status == "delivered":
        return 0
    else:
        raise ValueError(f"Unknown status: {status}")

def cancel_order(db, order_id, customer):
    """Cancel an order and return a dict with "result" and "refund_pence".

    Not found, or not theirs:  {"result": "not_found",   "refund_pence": 0}
    Already cancelled:         {"result": "already_cancelled", "refund_pence": 0}
    Delivered:                 {"result": "needs_human", "refund_pence": 0}
                               and leave the order as it is
    Otherwise:                 {"result": "cancelled",   "refund_pence": ...}
                               and set its status to "cancelled"
    """
    order = get_order(db, order_id, customer)
    if order is None:
        return {"result": "not_found", "refund_pence": 0}
    
    if order["status"] == "cancelled":
        return {"result": "already_cancelled", "refund_pence": 0}
    
    if order["status"] == "delivered":
        return {"result": "needs_human", "refund_pence": 0}
    
    refund = (order["price_pence"] * refund_percent(order["status"])) // 100
    db.execute(
        "UPDATE orders SET status = 'cancelled' WHERE id = ?",
        (order_id,)
    )
    db.commit()
    
    return {"result": "cancelled", "refund_pence": refund}
