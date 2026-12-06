#!/usr/bin/env python3
"""Fill in the user's connector names in the Plate Compare page.

Usage:
  python3 build_page.py --swiggy "Swiggy" --zomato "Zomato" --out plate-compare.html

Writes the page to --out and prints JSON with the artifact title and the
capability declaration the page needs.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "plate-compare.html")

SWIGGY_TOOLS = [
    "get_addresses", "search_restaurants", "search_menu", "get_restaurant_menu",
    "update_food_cart", "get_food_cart", "fetch_food_coupons", "apply_food_coupon",
    "get_food_orders", "get_food_order_details", "place_food_order", "track_food_order",
]
ZOMATO_TOOLS = [
    "get_saved_addresses_for_user", "get_restaurants_for_keyword", "get_menu_items_listing",
    "get_restaurant_menu_by_categories", "create_cart", "get_order_history",
    "checkout_cart", "get_order_tracking_info",
]


def js_string(name):
    # A double-quoted JS string that is also safe inside a <script> tag.
    return json.dumps(name).replace("<", "\\u003c").replace(">", "\\u003e")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--swiggy", default="Swiggy", help="Display name of the Swiggy connector")
    ap.add_argument("--zomato", default="Zomato", help="Display name of the Zomato connector")
    ap.add_argument("--out", default="plate-compare.html")
    a = ap.parse_args()

    sw, zo = a.swiggy.strip(), a.zomato.strip()
    if not sw or not zo or sw == zo:
        sys.exit("Give two different, non-empty connector names.")

    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()
    for ph in ('"__SWIGGY_SERVER__"', '"__ZOMATO_SERVER__"'):
        if html.count(ph) != 1:
            sys.exit(f"Template problem: expected one {ph}")
    html = html.replace('"__SWIGGY_SERVER__"', js_string(sw)).replace('"__ZOMATO_SERVER__"', js_string(zo))

    with open(a.out, "w", encoding="utf-8") as f:
        f.write(html)

    print(json.dumps({
        "out": os.path.abspath(a.out),
        "title": "Plate Compare",
        "capabilities": {"mcp": {"servers": [
            {"server": sw, "tools": SWIGGY_TOOLS},
            {"server": zo, "tools": ZOMATO_TOOLS},
        ]}},
    }, indent=2))


if __name__ == "__main__":
    main()
