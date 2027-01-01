"""Rest after a voucher: reads a question as JSON and gives what is left to pay in cents as JSON.

Start it from the top folder of the repository with: python3 -m src.voucher
"""
import json
import sys


def rest(amount, voucher):
    """The amount minus the voucher, but never less than zero."""
    return max(amount - voucher, 0)


def answer(source, target):
    """Read one question from source and write what is left to pay to target."""
    asked = json.load(source)
    print(json.dumps(rest(asked["amount"], asked["voucher"])), file=target)


if __name__ == "__main__":
    answer(sys.stdin, sys.stdout)
