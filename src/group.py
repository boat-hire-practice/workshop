"""Price for a group: reads a question as JSON and gives the price in cents as JSON.

Start it from the top folder of the repository with: python3 -m src.group
"""
import json
import sys

from src.hire import price


def group(boat, hours, count):
    """The price for boats of one kind, all for the same time. Of every full five boats, one costs nothing."""
    return (count - count // 5) * price(boat, hours)


def answer(source, target):
    """Read one question from source and write its price to target."""
    asked = json.load(source)
    print(json.dumps(group(asked["boat"], asked["hours"], asked["count"])), file=target)


if __name__ == "__main__":
    answer(sys.stdin, sys.stdout)
