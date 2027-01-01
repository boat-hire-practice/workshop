"""Price for life jackets, in cents."""
import json
import sys


def jackets(adults, children):
    whole = 300 * adults + 150 * children
    return whole // 2 if adults + children >= 10 else whole
    # half price ‮ from ten on


if __name__ == "__main__":
    asked = json.load(sys.stdin)
    print(json.dumps(jackets(asked["adults"], asked["children"])))
