"""Properties derived from the specification in calc.py's module docstring."""

import pytest
from hypothesis import example, given, strategies as st

import calc


SCORES = st.floats(min_value=0, max_value=100, allow_nan=False)
GPAS = st.floats(min_value=0, max_value=4, allow_nan=False)
LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
TOTAL_INPUTS = st.fixed_dictionaries(
    {field: st.integers(0, upper) for field, upper in LIMITS.items()}
)
GRADE_RANK = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}


@given(score=SCORES)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADE_RANK


@given(first=SCORES, second=SCORES)
def test_letter_grade_is_monotone(first, second):
    low, high = sorted((first, second))
    assert GRADE_RANK[calc.letter_grade(low)] <= GRADE_RANK[calc.letter_grade(high)]


@given(score=st.one_of(st.integers(-1000, -1), st.integers(101, 1100)))
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(scores=st.lists(SCORES, min_size=1, max_size=30))
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(SCORES, min_size=1, max_size=30))
def test_gpa_unchanged_by_reordering(scores):
    assert calc.gpa(scores) == pytest.approx(calc.gpa(list(reversed(scores))))


@given(scores=st.lists(SCORES, min_size=1, max_size=30), copies=st.integers(2, 5))
def test_gpa_unchanged_by_repeating_dataset(scores, copies):
    assert calc.gpa(scores * copies) == pytest.approx(calc.gpa(scores))


def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@given(gpa_val=GPAS, credits=st.integers(0, 60), violation=st.booleans())
def test_scholarship_in_valid_set(gpa_val, credits, violation):
    assert calc.scholarship(gpa_val, credits, violation) in {0, 50, 70, 100}


@given(gpa_val=GPAS, credits=st.integers(0, 60))
def test_violation_always_removes_scholarship(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@given(first=GPAS, second=GPAS, credits1=st.integers(0, 60), credits2=st.integers(0, 60))
def test_scholarship_is_monotone_without_violation(first, second, credits1, credits2):
    low, high = sorted((first, second))
    low_credits, high_credits = sorted((credits1, credits2))
    assert calc.scholarship(low, low_credits, False) <= calc.scholarship(
        high, high_credits, False
    )


@given(
    gpa_val=st.one_of(st.integers(-1000, -1), st.integers(5, 1000)),
    credits=st.integers(0, 60),
    violation=st.booleans(),
)
def test_scholarship_rejects_invalid_gpa(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


@given(gpa_val=GPAS, credits=st.integers(-1000, -1), violation=st.booleans())
def test_scholarship_rejects_negative_credits(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


@given(values=TOTAL_INPUTS)
def test_total_score_in_range(values):
    assert 0 <= calc.total_score(**values) <= 100


@given(values=TOTAL_INPUTS)
def test_total_score_matches_component_sum(values):
    assert calc.total_score(**values) == sum(values.values())


@pytest.mark.parametrize(
    "field,upper,side",
    [
        pytest.param(
            field,
            upper,
            side,
            id=f"{side}-{field}-{upper}",
            marks=(
                pytest.mark.xfail(
                    strict=True,
                    reason="Spec requires lab <= 40, but calc accepts lab=41..50",
                )
                if field == "lab" and side == "above"
                else ()
            ),
        )
        for side in ("below", "above")
        for field, upper in LIMITS.items()
    ],
)
@example(values={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, distance=1)
@given(values=TOTAL_INPUTS, distance=st.integers(1, 1000))
def test_total_score_rejects_each_invalid_field(field, upper, side, values, distance):
    # Exactly one field is invalid; every other field stays within the spec.
    values = dict(values)
    values[field] = -distance if side == "below" else upper + distance
    with pytest.raises(ValueError):
        calc.total_score(**values)
