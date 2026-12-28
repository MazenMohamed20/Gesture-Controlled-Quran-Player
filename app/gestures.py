"""Hand-gesture rules, kept free of OpenCV, MediaPipe and pygame.

The landmark indexes are MediaPipe's 21-point hand model. Only the y axis is
used: in image coordinates a smaller y is higher in the frame.
"""

# MediaPipe hand landmark indexes: (finger tip, finger middle joint)
FINGERS = (
    (8, 6),     # index
    (12, 10),   # middle
    (16, 14),   # ring
    (20, 18),   # pinky
)

OPEN_HAND = "OPEN HAND"
CLOSED_HAND = "CLOSED HAND"
UNKNOWN = "UNKNOWN"


def is_finger_open(hand_landmarks, tip, pip):
    """A finger counts as extended when its tip sits above its middle joint."""
    return hand_landmarks[tip].y < hand_landmarks[pip].y


def count_open_fingers(hand_landmarks):
    """How many of the four fingers are extended (0 to 4)."""
    return sum(
        is_finger_open(hand_landmarks, tip, pip)
        for tip, pip in FINGERS
    )


def is_open_palm(hand_landmarks):
    """An open hand: all four fingers extended."""
    return count_open_fingers(hand_landmarks) >= 4


def is_fist(hand_landmarks):
    """A fist: all four fingers folded."""
    return count_open_fingers(hand_landmarks) == 0


def classify_hand(hand_landmarks):
    """Return OPEN_HAND, CLOSED_HAND or UNKNOWN for one hand's landmarks."""
    if is_open_palm(hand_landmarks):
        return OPEN_HAND

    if is_fist(hand_landmarks):
        return CLOSED_HAND

    return UNKNOWN
