from src.detect import similarity


def test_similarity_is_one_for_identical_text():
    assert similarity("same", "same") == 1.0


def test_similarity_is_lower_for_changed_text():
    assert similarity("Source: A", "Source: B") < 1.0
