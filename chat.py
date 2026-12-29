"""Talk to the story bible in your terminal. Works once Tasks 1 and 2 pass.

There is no AI here yet. It shows which facts Arin would be allowed to use.
"""

from arin.bible import load_facts, search


def main():
    facts = load_facts()
    episode = int(input("Which episode have you watched up to? "))
    print("Ask Arin something. Press Enter on an empty line to stop.\n")
    while question := input("You:  ").strip():
        found = search(facts, question, episode)
        if not found:
            print("Arin: I don't know, or you haven't got there yet.\n")
        for fact in found:
            print(f"Arin: {fact['text']}  (episode {fact['episode']})")
        print()


if __name__ == "__main__":
    main()
