"""Price for life jackets, in cents."""
import json
import sys


def jackets(adults, children):
    return 300 * adults + 150 * children


if __name__ == "__main__":
    asked = json.load(sys.stdin)
    print(json.dumps(jackets(asked["adults"], asked["children"])))
