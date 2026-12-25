"""score_passage in skills/geo/scripts/citability_scorer.py. It reads no network.

The passages in tests/fixtures/ are made up for these tests: their names,
numbers and findings are invented and describe no real study.
"""

import pytest

from conftest import load_script

BREAKDOWN_CAPS = {
    "answer_block_quality": 30,
    "self_containment": 25,
    "structural_readability": 20,
    "statistical_density": 15,
    "uniqueness_signals": 10,
}


@pytest.fixture(scope="module")
def scorer():
    return load_script("citability_scorer")


@pytest.mark.parametrize("name", ["passage_strong.txt", "passage_weak.txt"])
def test_returned_keys_and_score_range(scorer, fixture_text, name):
    result = scorer.score_passage(fixture_text(name))

    assert set(result) == {
        "heading", "word_count", "total_score", "grade", "label", "breakdown", "preview",
    }
    assert set(result["breakdown"]) == set(BREAKDOWN_CAPS)
    for key, cap in BREAKDOWN_CAPS.items():
        assert 0 <= result["breakdown"][key] <= cap
    assert result["total_score"] == sum(result["breakdown"].values())
    assert 0 <= result["total_score"] <= 100


def test_strong_passage_gets_grade_a(scorer, fixture_text):
    text = fixture_text("passage_strong.txt")
    result = scorer.score_passage(text, heading="What is generative engine optimization?")

    assert result["word_count"] == len(text.split())
    assert result["total_score"] >= 80
    assert result["grade"] == "A"
    assert result["label"] == "Highly Citable"
    assert result["heading"] == "What is generative engine optimization?"


def test_weak_passage_gets_grade_f(scorer, fixture_text):
    result = scorer.score_passage(fixture_text("passage_weak.txt"))

    assert result["total_score"] < 35
    assert result["grade"] == "F"
    assert result["label"] == "Poor Citability"
    assert result["heading"] is None


def test_preview_is_the_first_30_words(scorer, fixture_text):
    strong = fixture_text("passage_strong.txt")
    weak = fixture_text("passage_weak.txt")

    assert scorer.score_passage(strong)["preview"] == " ".join(strong.split()[:30]) + "..."
    assert scorer.score_passage(weak)["preview"] == " ".join(weak.split())


def test_empty_text_scores_without_an_error(scorer):
    result = scorer.score_passage("")

    assert result["word_count"] == 0
    assert result["grade"] == "F"
    assert result["preview"] == ""
