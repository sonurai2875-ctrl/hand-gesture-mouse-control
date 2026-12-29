import unittest
from types import SimpleNamespace

from gesture import landmark_distance


class LandmarkDistanceTests(unittest.TestCase):
    def test_same_position_ignores_depth(self):
        a = SimpleNamespace(x=0.25, y=0.5, z=-0.1)
        b = SimpleNamespace(x=0.25, y=0.5, z=0.3)
        self.assertEqual(landmark_distance(a, b), 0)

    def test_horizontal_distance(self):
        a = SimpleNamespace(x=0.1, y=0.3)
        b = SimpleNamespace(x=0.18, y=0.3)
        self.assertAlmostEqual(landmark_distance(a, b), 0.08)

    def test_vertical_distance(self):
        a = SimpleNamespace(x=0.4, y=0.7)
        b = SimpleNamespace(x=0.4, y=0.2)
        self.assertAlmostEqual(landmark_distance(a, b), 0.5)

    def test_diagonal_distance_in_either_order(self):
        a = SimpleNamespace(x=0.1, y=0.2)
        b = SimpleNamespace(x=0.4, y=0.6)
        self.assertAlmostEqual(landmark_distance(a, b), 0.5)
        self.assertAlmostEqual(landmark_distance(b, a), 0.5)
