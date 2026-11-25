import pytest
from allpairspy import AllPairs

from quadratic import QuadraticEquation, NonZeroCoeffiecientError

parameters = [
    [-1, 0, 1],
    [-2, 0, 2],
    [-2, 0, 2],
]

pairwise_cases = list(AllPairs(parameters))

@pytest.mark.parametrize("a,b,c", pairwise_cases)
def test_pairwise_quadratic(a, b, c):
    if a == 0:
        with pytest.raises(NonZeroCoeffiecientError) as exc:
            QuadraticEquation(a, b, c)

        assert str(exc.value) == "Coefficient 'a' must be non-zero."
        return

    equation = QuadraticEquation(a, b, c)
    roots = equation.roots
    discriminant = b**2 - 4*a*c

    for root in roots:
        assert abs(a * root**2 + b * root + c) < 1e-10,\
        f"Every root does not satisfy the equation"

    if discriminant == 0:
        assert len(roots) == 1, f"Expected 1 root, but received {len(roots)}"
        assert roots[0] == pytest.approx(-b / (2 * a))
        assert not isinstance(roots[0], complex)
    else:
        assert len(roots) == 2, f"Expected 2 roots, but received {len(roots)}"
        assert sum(roots) == pytest.approx(-b / a)
        assert roots[0] != roots[1]

        if discriminant < 0:
            assert all(isinstance(root, complex) for root in roots)
        else:
            assert all(not isinstance(root, complex) for root in roots)
