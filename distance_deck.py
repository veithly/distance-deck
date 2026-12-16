"""Recover integer point configurations from unlabelled pairwise distances.

>>> distances([23, 20, 21])
(1, 2, 3)
>>> list(realizations([1, 2, 3]))
[(0, 1, 3), (0, 2, 3)]
>>> list(realizations([1, 2, 3], up_to_reflection=True))
[(0, 1, 3)]
>>> list(realizations([1, 1, 3]))
[]
"""
from collections import Counter
from itertools import combinations
from math import isqrt


def _integers(items):
    for x in items:
        if type(x) is not int:
            raise TypeError("expected integers, not booleans or floats")
        yield x


def distances(points):
    """Return the sorted positive distances of distinct integer points."""
    points = tuple(_integers(points))
    if len(set(points)) != len(points):
        raise ValueError("coincident points")
    return tuple(sorted(abs(a - b) for a, b in combinations(points, 2)))


def realizations(deck, *, up_to_reflection=False):
    """Yield each increasing integer solution translated to minimum zero.

    The input must contain one *positive* distance per unordered pair, with
    repetitions. An empty deck encodes the singleton. Invalid types and
    non-positive distances raise, but inconsistent decks yield nothing.
    """
    counts = Counter(_integers(deck))
    if any(x <= 0 for x in counts):
        raise ValueError("distances must be positive")
    if not counts:
        yield (0,)
        return
    discr = 1 + 8 * sum(counts.values())
    if isqrt(discr)**2 != discr:
        return
    width = max(counts)
    if counts.pop(width) != 1:
        return
    stack = [((0, width), counts)]
    while stack:
        fixed, left = stack.pop()
        if not left:
            if up_to_reflection and fixed > tuple(width - x for x in fixed[::-1]):
                continue
            yield fixed
            continue
        d = max(left)
        if 2*d < width or left[d] > 2:
            continue
        # With two copies both positions are forced, so take the right one first.
        # In the midpoint case one point pays both copies.
        options = (d,) if left[d] == 2 or d*2 == width else (d, width-d)
        for point in options:
            if point in fixed:
                continue
            need = Counter(abs(point-x) for x in fixed)
            if all(left[t] >= count for t, count in need.items()):
                stack.append((tuple(sorted(fixed + (point,))), left - need))
