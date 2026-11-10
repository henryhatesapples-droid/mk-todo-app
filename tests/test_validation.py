from datetime import date

import pytest

from todo.validation import InvalidTask, clean_due, clean_title


def test_title_is_trimmed():
    assert clean_title("  boodschappen ") == "boodschappen"


@pytest.mark.parametrize("raw", ["", "   ", "x" * 121])
def test_bad_titles_are_refused(raw):
    with pytest.raises(InvalidTask):
        clean_title(raw)


def test_due_in_past_is_refused():
    with pytest.raises(InvalidTask):
        clean_due("2020-01-01", today=date(2026, 11, 10))


def test_bad_date_format():
    with pytest.raises(InvalidTask):
        clean_due("31-12-2026", today=date(2026, 11, 10))
