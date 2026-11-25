import pytest
from itertools import permutations

from quadratic import QuadraticEquation, NonZeroCoeffiecientError

seeds = [
    pytest.param(1, -7, 12, id="two-real-positive-roots"),
    pytest.param(1, 1, -12, id="real-opposite-sign-roots"),
    pytest.param(1, -6, 9, id="repeated-root"),
    pytest.param(1, 4, 5, id="complex-roots"),
    pytest.param(-1, 0, 4, id="negative-a-zero-b"),
    pytest.param(1.5, 8.5, 0, id="fractional-zero-c"),
    pytest.param(1, 0, 0, id="repeated-zero-root"),
]

def assert_roots_match(actual, expected):
    """Compare all roots, regardless of their orders."""
    assert len(actual) == len(expected)

    assert any(
        list(order) == pytest.approx(expected)
        for order in permutations(actual)
    ), f"Actual roots: {actual}; expected roots: {expected}"

@pytest.mark.parametrize("a,b,c", seeds)
@pytest.mark.parametrize("k", [-3, 1.5, 2])
def test_scaling_coefficients_keeps_roots(k, a, b, c):
    source = QuadraticEquation(a, b, c)
    transformed = QuadraticEquation(k*a, k*b, k*c)

    assert_roots_match(source.roots, transformed.roots)

@pytest.mark.parametrize("a,b,c", seeds)
def test_negating_a_and_c_negates_roots(a, b, c):
    source = QuadraticEquation(a, b, c)
    transformed = QuadraticEquation(-a, b, -c)

    expected = [-roots for roots in transformed.roots]
    assert_roots_match(source.roots, expected)    

@pytest.mark.parametrize("a,b,c", seeds)
def test_negating_b_negates_roots(a, b, c):
    source = QuadraticEquation(a, b, c)
    transformed = QuadraticEquation(a, -b, c)

    expected = [-roots for roots in transformed.roots]
    assert_roots_match(source.roots, expected)   

@pytest.mark.parametrize("a,b,c", seeds)
def test_swapping_a_and_c_scales_roots(a, b, c):
    if c == 0:
        with pytest.raises(NonZeroCoeffiecientError) as exc:
            QuadraticEquation(c, b, a)

        assert str(exc.value) == "Coefficient 'a' must be non-zero."
        return

    source = QuadraticEquation(a, b, c)
    transformed = QuadraticEquation(c, b, a)

    expected = [(c/a) * root for root in transformed.roots]
    assert_roots_match(source.roots, expected)
