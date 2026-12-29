import pytest

from arin.bible import facts_known_by, load_facts, search


@pytest.fixture
def facts():
    return load_facts()


def ids(found):
    return [f["id"] for f in found]


def test_facts_load(facts):
    assert len(facts) == 12


# Task 1
def test_viewer_on_episode_1_knows_only_episode_1(facts):
    known = facts_known_by(facts, 1)
    assert {f["episode"] for f in known} == {1}
    assert len(known) == 7


def test_viewer_on_episode_3_knows_episodes_1_to_3(facts):
    assert {f["episode"] for f in facts_known_by(facts, 3)} == {1, 2, 3}


def test_new_viewer_knows_nothing(facts):
    assert facts_known_by(facts, 0) == []


# Task 2
def test_search_finds_the_right_fact(facts):
    assert ids(search(facts, "Where did Arin get that scar?", episode=1))[0] == "f05"


def test_search_ignores_capitals_and_punctuation(facts):
    assert "f03" in ids(search(facts, "VAYURA?!", episode=1))


def test_search_never_returns_a_spoiler(facts):
    found = search(facts, "Who was the stranger Arin saved?", episode=1, limit=12)
    assert "f02" in ids(found)
    assert "f10" not in ids(found)
    assert "f12" not in ids(found)


def test_same_question_is_answered_once_they_have_watched_it(facts):
    found = search(facts, "Who was the stranger Arin saved?", episode=4)
    assert ids(found)[0] == "f12"


def test_search_respects_the_limit(facts):
    assert len(search(facts, "Tell me about Arin", episode=4, limit=2)) == 2


def test_search_returns_nothing_when_nothing_matches(facts):
    assert search(facts, "pizza toppings", episode=4) == []


@pytest.mark.xfail(reason="Word matching cannot do this. Embeddings fix it in week 2.")
def test_marathi_question_finds_the_power_fact(facts):
    assert "f04" in ids(search(facts, "अरिनकडे कोणती शक्ती आहे?", episode=1))
