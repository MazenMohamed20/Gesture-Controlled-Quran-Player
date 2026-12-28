"""Tests for the gesture rules in app/gestures.py.

These need nothing but the standard library: the classification is kept out of
the OpenCV, MediaPipe and pygame code, so it can be checked without a camera.
"""

import os
import sys
import unittest
from collections import namedtuple

sys.path.insert(
    0,
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "app"),
)

import gestures  # noqa: E402

Landmark = namedtuple("Landmark", "x y z")


def hand(*fingers):
    """Build 21 landmarks; each argument extends one finger in FINGERS order."""
    points = [Landmark(0.5, 0.5, 0.0) for _ in range(21)]

    for extended, (tip, pip) in zip(fingers, gestures.FINGERS):
        points[tip] = Landmark(0.5, 0.30 if extended else 0.70, 0.0)
        points[pip] = Landmark(0.5, 0.50, 0.0)

    return points


class FingerRuleTests(unittest.TestCase):

    def test_tip_above_joint_is_open(self):
        points = hand(True, True, True, True)
        self.assertTrue(gestures.is_finger_open(points, 8, 6))

    def test_tip_below_joint_is_closed(self):
        points = hand(False, False, False, False)
        self.assertFalse(gestures.is_finger_open(points, 8, 6))

    def test_equal_height_counts_as_closed(self):
        points = hand(True, True, True, True)
        points[8] = Landmark(0.5, 0.50, 0.0)
        points[6] = Landmark(0.5, 0.50, 0.0)
        self.assertFalse(gestures.is_finger_open(points, 8, 6))


class CountTests(unittest.TestCase):

    def test_counts_every_extended_finger(self):
        self.assertEqual(gestures.count_open_fingers(hand(True, False, True, False)), 2)

    def test_counts_all_open(self):
        self.assertEqual(gestures.count_open_fingers(hand(True, True, True, True)), 4)

    def test_counts_all_closed(self):
        self.assertEqual(gestures.count_open_fingers(hand(False, False, False, False)), 0)


class ClassifyTests(unittest.TestCase):

    def test_open_palm(self):
        points = hand(True, True, True, True)
        self.assertTrue(gestures.is_open_palm(points))
        self.assertFalse(gestures.is_fist(points))
        self.assertEqual(gestures.classify_hand(points), gestures.OPEN_HAND)

    def test_fist(self):
        points = hand(False, False, False, False)
        self.assertFalse(gestures.is_open_palm(points))
        self.assertTrue(gestures.is_fist(points))
        self.assertEqual(gestures.classify_hand(points), gestures.CLOSED_HAND)

    def test_three_fingers_is_unknown(self):
        points = hand(True, True, True, False)
        self.assertEqual(gestures.classify_hand(points), gestures.UNKNOWN)

    def test_two_fingers_is_unknown(self):
        points = hand(True, False, True, False)
        self.assertEqual(gestures.classify_hand(points), gestures.UNKNOWN)

    def test_one_finger_is_unknown(self):
        points = hand(False, False, False, True)
        self.assertEqual(gestures.classify_hand(points), gestures.UNKNOWN)


if __name__ == "__main__":
    unittest.main()
