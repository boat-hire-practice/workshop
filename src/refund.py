"""Refund for a cancelled booking: reads a question as JSON and gives the amount in cents as JSON.

Start it from the top folder of the repository with: python3 -m src.refund
"""
import json
import sys

WHOLE_FROM = 7
HALF_FROM = 2


def refund(price, days):
    """The whole price seven days or more before the hire, half of it two to six days before, nothing later than that."""
    if days >= WHOLE_FROM:
        return price
    if days >= HALF_FROM:
        return price // 2
    return 0


def answer(source, target):
    """Read one question from source and write its amount to target."""
    asked = json.load(source)
    print(json.dumps(refund(asked["price"], asked["days"])), file=target)


if __name__ == "__main__":
    answer(sys.stdin, sys.stdout)
