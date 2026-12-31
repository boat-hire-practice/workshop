"""Fee for a boat that comes back late: reads a question as JSON and gives the amount in cents as JSON.

Start it from the top folder of the repository with: python3 -m src.late
"""
import json
import sys

from src.hire import HOUR


def late(boat, hours):
    """Every late hour costs the full hourly price of the boat."""
    return hours * HOUR[boat]


def answer(source, target):
    """Read one question from source and write its amount to target."""
    asked = json.load(source)
    print(json.dumps(late(asked["boat"], asked["hours"])), file=target)


if __name__ == "__main__":
    answer(sys.stdin, sys.stdout)
