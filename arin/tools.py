from arin.bible import facts_known_by, load_facts, search
from arin.orders import cancel_order, create_order, get_order, price_of


def make_tools(db, customer, episode):
    """Build Arin's tools for one customer. The AI can't change who they are."""

    def look_up_story(question: str):
        """Find story facts that answer a fan's question."""
        return [fact["text"] for fact in search(load_facts(), question, episode)]

    def recap_story():
        """Everything the fan has seen so far. Use for summaries and recaps."""
        return facts_known_by(load_facts(), episode)
    
    def quote_price(product: str):
        """Price in pence. Products: animated_short, mascot_pack, monthly_four."""
        try:
            return price_of(product)
        except ValueError as error:
            return str(error)

    def book_order(product: str, brief: str):
        """Book an order and return its number. The brief says what they want."""
        try:
            return create_order(db, customer, product, brief)
        except ValueError as error:
            return str(error)

    def check_order(order_id: int):
        """Look up one of this customer's orders by its number."""
        return get_order(db, order_id, customer) or "Order not found"
    
    def cancel_my_order(order_id: int):
        """Cancel one of this customer's orders and return the refund in pence."""
        return cancel_order(db, order_id, customer)

    return [look_up_story, recap_story, quote_price, book_order, check_order, cancel_my_order]