"""The story bible: what is true in the story, and when the viewer learns it."""

import json
from pathlib import Path

DATA = Path(__file__).parent.parent / "data"

# Words too common to help a search.
STOPWORDS = {
    "a", "an", "and", "are", "did", "do", "does", "for", "he", "his", "how",
    "in", "is", "it", "me", "of", "on", "the", "to", "was", "what", "when",
    "who", "why", "you", "your",
}


def load_facts():
    """Return every fact in the story as a list of dicts. (Done for you.)"""
    with open(DATA / "bible.json", encoding="utf-8") as f:
        return json.load(f)["facts"]


def facts_known_by(facts, episode):
    """Return only the facts a viewer knows after watching up to `episode`.

    A viewer on episode 2 knows facts from episodes 1 and 2, not 3.
    Keep the facts in their original order.
    """
    known = []
    for fact in facts:
        if fact['episode']<=episode:
            known.append(fact)
    return known

def clean_words(text):
    """Return the useful words in text, lowercase and without punctuation."""
    words = []
    for word in text.lower().split():
        word = word.strip(".,?!")
        if word not in STOPWORDS:
            words.append(word)
    return words 

def search(facts, question, episode, limit=3):
    """Return up to `limit` facts that help answer `question`, best first.

    1. Throw away facts the viewer has not reached. Reuse facts_known_by.
    2. Split the question into lowercase words. Drop punctuation and STOPWORDS.
    3. Score each fact: how many question words appear in its text or topic?
    4. Drop facts that score 0. Sort the rest, highest score first.
    """
    
    # Clean the question and every card the fan is allowed to see
    question_words = clean_words(question)
    cards = []
    for fact in facts_known_by(facts, episode):
        cards.append((fact, clean_words(fact["text"] + " " + fact["topic"])))

    # Rare words score more: a word on 1 card is worth 1, a word on 5 cards only 1/5
    scored = []
    for fact, fact_words in cards:
        score = 0
        for word in question_words:
            if word in fact_words:
                score = score + 1 / sum(word in words for _, words in cards)
        if score > 0:
            scored.append((score, fact))

    # Best scores first, then keep only the cards
    scored.sort(key=lambda pair: pair[0], reverse=True)
    best = [fact for score, fact in scored]
    return best[:limit]