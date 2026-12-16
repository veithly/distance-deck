import unittest
from collections import defaultdict
from itertools import combinations
from distance_deck import distances, realizations


class DeckTests(unittest.TestCase):
    def test_every_normalized_subset_through_width_twelve(self):
        oracle = defaultdict(set)
        for w in range(1, 13):
            for mask in range(1 << (w-1)):
                s = (0,) + tuple(j for j in range(1, w) if mask & 1 << (j-1)) + (w,)
                key = tuple(sorted(b-a for a,b in combinations(s, 2)))
                self.assertEqual(distances(s), key)
                oracle[key].add(s)
        for deck, solutions in oracle.items():
            self.assertCountEqual(realizations(iter(deck)), solutions)
            reps = [s for s in solutions if s <= tuple(s[-1]-i for i in s[::-1])]
            self.assertCountEqual(realizations(deck, up_to_reflection=True), reps)

    def test_four_solutions(self):
        deck = distances([0,1,4,10,12,17])
        self.assertCountEqual(realizations(deck, up_to_reflection=True),
                              [(0,1,4,10,12,17), (0,1,8,11,13,17)])
        self.assertEqual(len(list(realizations(deck))), 4)

    def test_extreme(self):
        big = 10**120
        self.assertEqual(list(realizations([big, big, 2*big])), [(0,big,2*big)])
        self.assertEqual(distances([-8,-7,-3]), (1,4,5))
        self.assertEqual(list(realizations([])), [(0,)])
        self.assertEqual(list(realizations([1])), [(0,1)])

    def test_errors(self):
        for deck in ([1, 2], [1, 2, 2], [1, 2, 9], [1,1,1,1,2,4]):
            self.assertEqual(list(realizations(deck)), [])
        for x in ([True], ["4"], [1.5]):
            with self.assertRaises(TypeError):
                list(realizations(x))
        for x in ([0],[1,-1]):
            with self.assertRaises(ValueError):
                list(realizations(x))
        with self.assertRaises(ValueError):
            distances([3,3])


if __name__ == "__main__":
    unittest.main()
