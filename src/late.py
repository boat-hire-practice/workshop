"""Fee for a boat that comes back late, in cents."""
import json
import sys

from src.hire import HOUR


def late(boat, hours):
    """Every late hour costs the full price."""
    return hours * HOUR[boat]


if __name__ == "__main__":
    asked = json.load(sys.stdin)
    print(json.dumps(late(asked["boat"], asked["hours"])))
