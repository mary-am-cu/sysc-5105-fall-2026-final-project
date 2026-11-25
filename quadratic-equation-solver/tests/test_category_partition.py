import pytest

from quadratic import QuadraticEquation, NonZeroCoeffiecientError

"""

Characteristics     |                 Blocks
-----------------------------------------------------------
a = 0?              | A1: Yes, A2: No
b = 0?              | B1: Yes, B2: No
c = 0?              | C1: Yes, C2: No
(b*b - 4ac)         | D1: Negative, D2: Zero, D3: Positive
------------------------------------------------------------

Constraints:
- A1 is an [Error], test separately.
- For A2:
 - C1 and B1 follows D2.
 - C1 and B2 follows D3.
 - C2 and B1 excludes D2.

Selection:
- Covers all feasible combinations of non-error blocks (ACoC).
- Includes additional cases with positive and negative coefficients.
- Includes boundary cases around D2.

"""

blocks_values = [
    pytest.param(0, 1, 0,           id="A1 [Error]"),

    pytest.param(1, 0, 0,           id="(A2, B1, C1, D2)"),
    pytest.param(-1, 0, 0,          id="(A2, B1, C1, D2)"),

    pytest.param(1, 0, 1,           id="(A2, B1, C2, D1)"),
    pytest.param(-1, 0, -1,         id="(A2, B1, C2, D1)"),
    pytest.param(-1e-10, 0, -1,     id="(A2, B1, C2, D1)"),
    pytest.param(1e-10, 0, -1,      id="(A2, B1, C2, D3)"),
    pytest.param(-1, 0, 1,          id="(A2, B1, C2, D3)"),
    pytest.param(1, 0, -1,          id="(A2, B1, C2, D3)"),

    pytest.param(1, 1, 0,           id="(A2, B2, C1, D3)"),
    pytest.param(1, -1, 0,          id="(A2, B2, C1, D3)"),
    pytest.param(-1, 1, 0,          id="(A2, B2, C1, D3)"),
    pytest.param(-1, -1, 0,         id="(A2, B2, C1, D3)"),

    pytest.param(1, 1, 1,           id="(A2, B2, C2, D1)"),
    pytest.param(1, -1, 1,          id="(A2, B2, C2, D1)"),
    pytest.param(-1, 1, -1,         id="(A2, B2, C2, D1)"),
    pytest.param(-1, -1, -1,        id="(A2, B2, C2, D1)"),
    pytest.param(4, 4, 1 + (1e-10), id="(A2, B2, C2, D1)"),
    pytest.param(4, 4, 1,           id="(A2, B2, C2, D2)"),
    pytest.param(4, 4, 1 - (1e-10), id="(A2, B2, C2, D3)"),
    pytest.param(1, 1, -1,          id="(A2, B2, C2, D3)"),
    pytest.param(-1, 1, 1,          id="(A2, B2, C2, D3)"),
    pytest.param(1, -1, -1,         id="(A2, B2, C2, D3)"),
    pytest.param(-1, -1, 1,         id="(A2, B2, C2, D3)"),
    pytest.param(3, -8, 2,          id="(A2, B2, C2, D3)"),
]

@pytest.mark.parametrize("a,b,c", blocks_values)
def test_category_partition(a, b, c):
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
