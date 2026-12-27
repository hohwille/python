import unittest

from geo.types import Point


class PointTest(unittest.TestCase):
    def test_point(self):
        point = Point(x=1, y=2)
        self.assertEqual(point.x, 1)
        self.assertEqual(point.y, 2)


if __name__ == "__main__":
    unittest.main()
