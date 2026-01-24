import pytest

from main import is_even, main


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, True),
        (1, False),
        (2, True),
        (3, False),
        (10, True),
        (11, False),
        (-1, False),
        (-2, True),
        (-101, False),
        (-102, True),
    ],
)
def test_is_even_integers(n: int, expected: bool) -> None:
    assert is_even(n) is expected


def test_is_even_raises_typeerror_for_non_int() -> None:
    # The implementation uses modulo; non-numeric types should raise TypeError.
    with pytest.raises(TypeError):
        is_even("2")  # type: ignore[arg-type]


def test_main():
    main()
