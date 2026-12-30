from arin.graph import make_arin
from arin.orders import connect

customer = input("Your name: ").strip().lower()
episode = int(input("Which episode have you watched up to? "))
arin = make_arin(connect("arin.db"), customer, episode)
config = {"configurable": {"thread_id": customer}}

while question := input("\nYou:  ").strip():
    result = arin.invoke({"messages": [("user", question)]}, config)
    print("Arin:", result["messages"][-1].text)