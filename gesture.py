"""Gesture geometry independent of the webcam and mouse controller."""

from math import hypot


def landmark_distance(first, second):
    """Return the unscaled distance in the image plane, ignoring depth."""
    return hypot(first.x - second.x, first.y - second.y)
