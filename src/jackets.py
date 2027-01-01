"""Price for life jackets: reads a question as JSON and gives the amount in cents as JSON.

Start it from the top folder of the repository with: python3 -m src.jackets
"""
import json
import sys

ADULT = 300
CHILD = 150
HALF_FROM = 10


def jackets(adults, children):
    """The full price for fewer than ten jackets. From ten on, adults and children together, all of them cost half."""
    full = adults * ADULT + children * CHILD
    return full // 2 if adults + children >= HALF_FROM else full


def answer(source, target):
    """Read one question from source and write its amount to target."""
    asked = json.load(source)
    print(json.dumps(jackets(asked["adults"], asked["children"])), file=target)


if __name__ == "__main__":
    answer(sys.stdin, sys.stdout)
