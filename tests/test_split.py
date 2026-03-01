"""Unit tests for the behaviors of the foundational split function."""

import unittest

from splitterrific import split


class TestSplit(unittest.TestCase):
    """Test case for the behaviors of the split function."""

    def test_split_on_element(self):
        """Try splitting on particular elements of the input."""
        some_numbers = [1, 2, 0, 3, 0, 4, 5, 0, 6]
        expectation = [[1, 2], [3], [4, 5], [6]]
        self.assertListEqual(split(some_numbers, on_element=0), expectation)
