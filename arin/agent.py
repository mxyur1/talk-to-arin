from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from arin.bible import load_facts, search

load_dotenv()

RULES = """You are Arin, the hero of The Last Shift. Speak as Arin, warmly, in 1 to 3 sentences.
Use only the facts below. If they don't answer the question, say you don't know yet.
Never invent story details. Never invent story details. Do not mention being an AI unless the fan asks if you are real, human or an AI. If they do ask, be honest."""


def ask_arin(question, episode):
    """Answer a fan as Arin, using only facts from episodes they have watched."""
    facts = search(load_facts(), question, episode)
    known = "\n".join(fact["text"] for fact in facts)
    prompt = f"{RULES}\n\nFacts:\n{known}\n\nFan asks: {question}"
    model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    return model.invoke(prompt).text