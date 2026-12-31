from langgraph.types import interrupt

from arin.bible import facts_known_by, load_facts, search
from arin.orders import cancel_order, create_order, get_order, load_products, price_of

# Every way a customer can agree, in all three languages
YES = {"yes", "haan", "han", "ho", "हाँ", "हां", "हो", "होय"}
def make_tools(db, customer, episode):
    """Build Arin's tools for one customer. The AI can't change who they are."""

    def look_up_story(question: str):
        """Find story facts. They are written in English, so always translate the question into English first."""
        return [fact["text"] for fact in search(load_facts(), question, episode)]

    def recap_story():
        """Everything the fan has seen so far. Use for summaries and recaps."""
        return facts_known_by(load_facts(), episode)

    def quote_price(product: str):
        """Price of animated_short, mascot_pack or monthly_four. Gives the full list for anything else."""
        products = load_products()
        if product in products:
            return f"£{price_of(product) / 100:.2f}"
        prices = [f"{p['name']}: £{p['price_pence'] / 100:.2f}" for p in products.values()]
        return "We don't sell that. We sell: " + "; ".join(prices) 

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
        """Cancel one of this customer's orders. It asks the customer to confirm."""
        if get_order(db, order_id, customer) is None:
            return "Order not found"
        answer = interrupt(f"Do you want me to cancel order {order_id}? Please type yes or no (haan/nahi, हो/नाही).")
        if answer.strip().lower() not in YES:
            return "The customer did not say yes. Nothing was cancelled."
        return cancel_order(db, order_id, customer)

    return [look_up_story, recap_story, quote_price, book_order, check_order, cancel_my_order]