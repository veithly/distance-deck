# distance-deck

Reconstruct a finite set of distinct integer positions, given only its list of
positive pairwise distances. No third-party dependencies. Python 3.9+.

~~~python
>>> from distance_deck import distances, realizations
>>> measurements = distances([-4, -3, -1])
>>> list(realizations(measurements))
[(0, 1, 3), (0, 2, 3)]
>>> list(realizations(measurements, up_to_reflection=True))
[(0, 1, 3)]

~~~

The sorted results start at zero. Distances are counted once per unordered
pair; repeats matter. Empty input represents the one-point solution. Inputs
are exact Python integers. Zero distances and coincident points are invalid.
An inconsistent positive deck yields nothing. Absolute positions cannot be
recovered from distances alone.

With the endpoints already fixed at zero and the diameter, the largest
unexplained distance must join a missing point to an endpoint. Try both
possible positions; if this distance occurs twice, the two endpoint demands
are both forced, so use a canonical order. Debit all new distances with
multiplicity and reject deficits. Sparse counters avoid allocating by the
magnitude of coordinates. Reconstruction may branch exponentially, and
materializing the pairwise distances takes quadratic space in the number of
points. Limit input sizes when processing untrusted measurements.

Run `python -m unittest -v` and `python -m doctest distance_deck.py`.
The tests compare all 4,095 normalized configurations of diameters 1 to 12
against an independent catalogue and exercise a non-congruent collision.

MIT licensed.
