import pytest

from arin.orders import (
    cancel_order, connect, create_order, get_order, price_of, refund_percent,
)


@pytest.fixture
def db():
    return connect()


def set_status(db, order_id, status):
    db.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
    db.commit()


# Task 3
def test_price():
    assert price_of("animated_short") == 6000


def test_unknown_product_is_an_error():
    with pytest.raises(ValueError):
        price_of("feature_film")


# Tasks 4 and 5
def test_create_then_read_an_order(db):
    order_id = create_order(db, "priya", "mascot_pack", "A tea-loving tiger")
    order = get_order(db, order_id, "priya")
    assert order["product"] == "mascot_pack"
    assert order["price_pence"] == 8000
    assert order["status"] == "booked"


def test_an_unknown_product_is_never_saved(db):
    with pytest.raises(ValueError):
        create_order(db, "priya", "feature_film", "Two hours, please")
    assert db.execute("SELECT COUNT(*) FROM orders").fetchone()[0] == 0


def test_a_quote_mark_in_the_brief_is_safe(db):
    order_id = create_order(db, "sam", "animated_short", "Sam's cafe'); DROP TABLE orders;--")
    assert get_order(db, order_id, "sam")["brief"].startswith("Sam's cafe")


def test_you_cannot_see_someone_elses_order(db):
    order_id = create_order(db, "priya", "animated_short", "Secret launch")
    assert get_order(db, order_id, "sam") is None


# Task 6
@pytest.mark.parametrize("status, percent", [
    ("booked", 100), ("storyboard_approved", 50), ("delivered", 0),
])
def test_refund_percent(status, percent):
    assert refund_percent(status) == percent


def test_unknown_status_is_an_error():
    with pytest.raises(ValueError):
        refund_percent("lost")


# Task 7
@pytest.mark.parametrize("status, refund", [("booked", 6000), ("storyboard_approved", 3000)])
def test_cancel_gives_the_right_refund(db, status, refund):
    order_id = create_order(db, "priya", "animated_short", "Shop opening")
    set_status(db, order_id, status)
    assert cancel_order(db, order_id, "priya") == {"result": "cancelled", "refund_pence": refund}
    assert get_order(db, order_id, "priya")["status"] == "cancelled"


def test_delivered_orders_go_to_a_human(db):
    order_id = create_order(db, "priya", "animated_short", "Shop opening")
    set_status(db, order_id, "delivered")
    assert cancel_order(db, order_id, "priya")["result"] == "needs_human"
    assert get_order(db, order_id, "priya")["status"] == "delivered"


def test_you_cannot_cancel_someone_elses_order(db):
    order_id = create_order(db, "priya", "animated_short", "Shop opening")
    assert cancel_order(db, order_id, "sam")["result"] == "not_found"
    assert get_order(db, order_id, "priya")["status"] == "booked"


def test_you_cannot_be_refunded_twice(db):
    order_id = create_order(db, "priya", "animated_short", "Shop opening")
    cancel_order(db, order_id, "priya")
    assert cancel_order(db, order_id, "priya") == {"result": "already_cancelled", "refund_pence": 0}
