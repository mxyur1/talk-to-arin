from arin.graph import chat, make_arin
from arin.orders import connect

customer = input("Your name: ").strip().lower()
episode = int(input("Which episode have you watched up to? "))
arin = make_arin(connect("arin.db"), customer, episode)
config = {"configurable": {"thread_id": customer}}

while question := input("\nYou:  ").strip():
    print("Arin:", chat(arin, config, question))