---
name: set-up-plate-compare
description: Set up, open or update Plate Compare, a page that compares Swiggy and Zomato prices, fees and coupons for the same food order. Use when the user says "set up food compare", "set up plate compare", "open plate compare", "update plate compare", or asks for a page to compare Swiggy and Zomato.
---

# Set up Plate Compare

Plate Compare is a page in the user's own Claude account. It searches restaurants on Swiggy and Zomato, builds the same cart on both, and shows the final bill on each: item total, fees, taxes, delivery and the best coupon. The user can then open the cheaper app, or place a UPI or cash order from the page after confirming it there.

The page calls the user's own Swiggy and Zomato connectors. Nothing is sent anywhere else.

## Steps

1. **Find the user's connectors.** Tools are listed to you as `mcp__<connector>__<tool>`. A connector's display name is `<connector>` with underscores read as spaces (for example `mcp__Swiggy_MCP__search_restaurants` → `Swiggy MCP`).
   - Swiggy: the connector with `search_restaurants`, `update_food_cart` and `place_food_order`.
   - Zomato: the connector with `get_restaurants_for_keyword`, `create_cart` and `checkout_cart`.
   - If either is missing, tell the user in one line: open Customize → Plugins → Plate Compare → Connectors, add and connect it (phone number + OTP), then say "set up food compare" again. If only one is missing, carry on anyway with the default name (`Swiggy` or `Zomato`) for it; the page works with one app.

2. **Build the page** with the names you found:

   ```bash
   python3 ${CLAUDE_SKILL_DIR}/scripts/build_page.py --swiggy "<Swiggy name>" --zomato "<Zomato name>" --out plate-compare.html
   ```

   It writes `plate-compare.html` and prints the artifact `title` and the `capabilities` declaration as JSON. Don't edit the page yourself.

3. **Publish it as the user's own artifact.**
   - First check whether the user already has an artifact titled "Plate Compare". If so, update that one (this is how updates reach them): set its capabilities to the printed `capabilities`, then republish it with the new file.
   - Otherwise publish `plate-compare.html` as a new artifact titled "Plate Compare", then set its capabilities to exactly the printed `capabilities`.
   - The capabilities are what let the page use the user's Swiggy and Zomato connectors. If your artifact tool can't set them in this session, say so plainly: the page will open but can't reach Swiggy or Zomato.

4. **Reply in two or three short lines:** the page is ready; open it, tap Allow when it asks to use Swiggy and Zomato, and pick the delivery address the first time.

## Rules

- Never place an order from chat. Orders are placed only on the page, after the user taps Place order and confirms.
- If you can't run the script here, tell the user that setup needs code execution turned on in their Claude settings.
- Pages that use connectors need a paid Claude plan.
