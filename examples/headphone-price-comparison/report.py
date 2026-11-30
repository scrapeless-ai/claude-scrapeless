"""Show offers from the saved headphone comparison without a network request."""

import argparse
import json
from pathlib import Path

SNAPSHOT = Path(__file__).resolve().parent / "snapshot"


def read_sample(name):
    return json.loads((SNAPSHOT / f"{name}.json").read_text(encoding="utf-8"))


def print_shopping_offers():
    for offer in read_sample("shopping")["shopping_results"]:
        condition = offer.get("second_hand_condition") or "unspecified"
        print(f"#{offer['position']:2}  {offer['price']:>8}  {offer['source']:22} {condition}")
        print(f"    {offer['title']}")


def print_amazon_offers():
    for offer in read_sample("amazon")["organic"]:
        print(f"#{offer['pos']:2}  {offer['asin']}  {offer['price'] or 'no price'}")
        print(f"    {offer['title']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", choices=["shopping", "amazon"])
    args = parser.parse_args()
    if args.source == "shopping":
        print_shopping_offers()
    else:
        print_amazon_offers()


if __name__ == "__main__":
    main()
