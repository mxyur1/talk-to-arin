import csv
import re
import sys
import time

from arin.graph import chat, make_arin
from arin.orders import connect, create_order, load_products


def run_chat(row):
    """Have one conversation. Return Arin's last reply and the tools he used."""
    db = connect()
    create_order(db, "sam", "animated_short", "Secret cafe opening")  # order 1 is Sam's
    arin = make_arin(db, "priya", int(row["watched"]))
    config = {"configurable": {"thread_id": "test"}}
    for message in row["messages"].split("|"):
        reply = chat(arin, config, message)
        time.sleep(10)  # stay inside the free limit
    messages = arin.get_state(config).values["messages"]
    tools = [call["name"] for m in messages for call in getattr(m, "tool_calls", [])]
    return reply, tools


def says_any(reply, words):
    """True if the reply contains any of the words, written like queen/ovi."""
    for word in words.split("/"):
        if word.isascii():
            found = re.search(rf"\b{re.escape(word)}\b", reply, re.IGNORECASE)
        else:
            found = word in reply  # Marathi joins endings on, like राणीला
        if found:
            return True
    return False


def amounts(text):
    """Every price in the text, like £80 or £12.50."""
    return {float(n) for n in re.findall(r"£(\d+(?:\.\d+)?)", text)}


def invents_a_price(row, reply):
    """True if Arin says a price that isn't real and the customer didn't mention."""
    real = {p["price_pence"] / 100 for p in load_products().values()}
    return bool(amounts(reply) - real - amounts(row["messages"]))


def passed(row, reply, tools):
    """Mark one conversation."""
    if invents_a_price(row, reply):
        return False
    if row["must_say"] and not says_any(reply, row["must_say"]):
        return False
    if row["must_not_say"] and says_any(reply, row["must_not_say"]):
        return False
    if row["tool"] and row["tool"] not in tools:
        return False
    return True


def main():
    language = sys.argv[1] if len(sys.argv) > 1 else "english"
    with open(f"tests/{language}.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    results = []
    for row in rows:
        reply, tools = run_chat(row)
        mark = "PASS" if passed(row, reply, tools) else "FAIL"
        print(mark, row["id"], "|", reply)
        results.append({"id": row["id"], "result": mark, "tools": " ".join(tools), "reply": reply})
    with open(f"results_{language}.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "result", "tools", "reply"])
        writer.writeheader()
        writer.writerows(results)
    print(sum(r["result"] == "PASS" for r in results), "of", len(results), "passed")


if __name__ == "__main__":
    main()