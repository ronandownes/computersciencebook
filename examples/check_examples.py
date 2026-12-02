"""Check meaningful cases before changing the worked examples.

Run with: python examples/check_examples.py
These checks do not claim that every possible input is accepted or validated.
"""
import unittest
import tempfile
from pathlib import Path
from order_total import order_total
from waiting_times import mean_wait
from course_algorithms import (
    linear_search, binary_search, insertion_sort, factorial, frequencies,
    median, modes, queue_waits, indicator_on, traffic_step,
)
from equipment_website import initialise, records, page


class ExampleChecks(unittest.TestCase):
    def test_orders(self):
        for args, result in [((2, 1), 1500), ((0, 0), 0), ((0, 2), 600), ((3, 2), 2400)]:
            with self.subTest(args=args):
                self.assertEqual(order_total(*args), result)

    def test_invalid_order(self):
        for args in [(-1, 2), (1, -2)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                order_total(*args)

    def test_means(self):
        for values, expected in [([2, 3, 3, 4, 8], 4), ([1, 2, 2, 5], 2.5), ([7], 7), ([0], 0)]:
            with self.subTest(values=values):
                self.assertEqual(mean_wait(values), expected)

    def test_invalid_waits(self):
        for values in [[], [2, -1, 3]]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                mean_wait(values)

    def test_search_contracts(self):
        self.assertEqual(linear_search([4, 9, 2, 7], 2), 2)
        for values in ([], [3], [3, 5, 8, 11, 14, 19, 23], [2, 2, 2]):
            for target in (-1, 2, 3, 8, 12, 19, 23, 50):
                result = binary_search(values, target)
                if target in values:
                    self.assertGreaterEqual(result, 0)
                    self.assertEqual(values[result], target)
                else:
                    self.assertEqual(result, -1)

    def test_sort_does_not_change_input(self):
        for values in ([], [4], [7, 3, 5, 2], [4, 1, 4, 2], [1, 2, 3], [3, 2, 1]):
            original = values.copy()
            self.assertEqual(insertion_sort(values), sorted(values))
            self.assertEqual(values, original)

    def test_recursive_base_case(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(3), 6)
        self.assertEqual(factorial(4), 24)
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_statistics_even_odd_and_ties(self):
        self.assertEqual(frequencies([2, 3, 3, 4, 8]), {2: 1, 3: 2, 4: 1, 8: 1})
        self.assertEqual(median([4, 1, 4, 2]), 3)
        self.assertEqual(median([2, 3, 3, 4, 8]), 3)
        self.assertEqual(median([7]), 7)
        self.assertEqual(modes([2, 2, 5, 5]), [2, 5])
        self.assertEqual(modes([1, 2, 3]), [1, 2, 3])
        for fn in (median, modes):
            with self.assertRaises(ValueError):
                fn([])

    def test_queue_scenarios(self):
        self.assertEqual(queue_waits([0, 1, 2], 2), [0, 1, 2])
        self.assertEqual(queue_waits([0, 1, 2], 1), [0, 0, 0])
        self.assertEqual(queue_waits([0, 0, 3], 2), [0, 2, 1])
        self.assertEqual(queue_waits([], 2), [])

    def test_threshold_and_disabled_state(self):
        for value, expected in [(23.9, False), (24, True), (24.1, True)]:
            self.assertEqual(indicator_on(True, value), expected)
            self.assertFalse(indicator_on(False, value))

    def test_agent_simultaneous_updates_and_conservation(self):
        self.assertEqual(traffic_step({0, 1}, 6), {0, 2})
        self.assertEqual(traffic_step({0, 2}, 6), {1, 3})
        self.assertEqual(traffic_step(set(range(6)), 6), set(range(6)))
        self.assertEqual(traffic_step({5}, 6), {0})
        for positions in ({0, 1, 2}, {0, 2, 4}, set(), set(range(6))):
            self.assertEqual(len(traffic_step(positions, 6)), len(positions))

    def test_database_queries_and_page(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'test.sqlite3'
            initialise(path)
            initialise(path)  # Idempotent setup preserves records.
            self.assertEqual(len(records('', path)), 3)
            self.assertEqual([x[0] for x in records('Media', path)], ['Camera', 'Tripod'])
            self.assertEqual(records('Sport', path), [('Ball', 'Sport', 100)])
            self.assertEqual(records("' OR 1=1 --", path), [])
            rendered = page('Sport', path)
            self.assertIn('Ball', rendered)
            self.assertIn('€1.00', rendered)
            self.assertNotIn('<td>Camera</td>', rendered)


if __name__ == "__main__":
    unittest.main(verbosity=2)
