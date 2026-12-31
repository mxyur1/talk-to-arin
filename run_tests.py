import csv
import re
import sys
import time

from arin.graph import chat, make_arin
from arin.orders import connect, create_order, load_products


def save(language, results):
    """Write the results so far, so a crash never loses them."""
    with open(f"results_{language}.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "result", "tools", "reply"])
        writer.writeheader()
        writer.writerows(results)


def main():
    language = sys.argv[1] if len(sys.argv) > 1 else "english"
    with open(f"tests/{language}.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    results = []
    for row in rows:
        try:
            reply, tools = run_chat(row)
        except Exception as error:
            print("STOPPED at", row["id"], "|", str(error)[:200])
            break
        mark = "PASS" if passed(row, reply, tools) else "FAIL"
        print(mark, row["id"], "|", reply)
        results.append({"id": row["id"], "result": mark, "tools": " ".join(tools), "reply": reply})
        save(language, results)
    good = sum(r["result"] == "PASS" for r in results)
    print(good, "of", len(results), "passed.", len(rows) - len(results), "not tested.")


if __name__ == "__main__":
    main()