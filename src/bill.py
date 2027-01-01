"""Bill for a hire: reads a question as JSON and gives the amount in cents as JSON.

Start it from the top folder of the repository with: python3 -m src.bill
"""
import json
import sys

from src.hire import deposit, price
from src.late import late


def bill(boat, hours, late_hours, member):
    """The price plus the late fee minus the deposit. Below zero if the deposit is larger than both together."""
    return price(boat, hours) + late(boat, late_hours) - deposit(boat, member)


def answer(source, target):
    """Read one question from source and write its amount to target."""
    asked = json.load(source)
    amount = bill(asked["boat"], asked["hours"], asked["late"], asked["member"])
    print(json.dumps(amount), file=target)


if __name__ == "__main__":
    answer(sys.stdin, sys.stdout)
