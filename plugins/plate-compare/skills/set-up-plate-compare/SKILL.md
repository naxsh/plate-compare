---
name: set-up-plate-compare
description: Set up, open or update Plate Compare, a page that compares Swiggy and Zomato prices, fees and coupons for the same food order. Use when the user says "set up food compare", "set up plate compare", "open plate compare", "update plate compare", or asks for a page to compare Swiggy and Zomato.
---

# Set up Plate Compare

Plate Compare is a page in the user's own Claude account. It searches restaurants on Swiggy and Zomato, builds the same cart on both, and shows the final bill on each: item total, fees, taxes, delivery and the best coupon. The user can then open the cheaper app, or place a UPI or cash order from the page after confirming it there.

The page calls the user's own Swiggy and Zomato connectors. Nothing is sent anywhere else.

## Steps

1. **Find the user's connectors.** Tools are listed to you as `mcp__<connector>__<tool>`. A connector's display name is `<connector>` with underscores read as spaces (for example `mcp__Swiggy_MCP__search_restaurants` means `Swiggy MCP`).
   - Swiggy: the connector with `search_restaurants`, `update_food_cart` and `place_food_order`.
   - Zomato: the connector with `get_restaurants_for_keyword`, `create_cart` and `checkout_cart`.
   - If either is missing, tell the user in one line: open Customize, then Plugins, then Plate Compare, then Connectors, add and connect it (phone number and OTP), then say "set up food compare" again. If only one is missing, carry on with the default name (`Swiggy` or `Zomato`) for it; the page works with one app.

2. **Make the page file.** `page.md` in this skill's folder holds the whole page inside one fenced `html` block. Save everything between the line that opens that block and the line that closes it, exactly as it is, to a file named `plate-compare.html`. Then make exactly two changes in that file:
   - replace `"__SWIGGY_SERVER__"`, including its quotes, with the Swiggy display name as a double-quoted string, for example `"Swiggy"`;
   - replace `"__ZOMATO_SERVER__"`, including its quotes, with the Zomato display name, for example `"Zomato"`.

   Each placeholder appears once. Change nothing else in the page.

3. **Publish it as the user's own artifact**, titled "Plate Compare".
   - First check whether the user already has an artifact titled "Plate Compare". If so, update that one (this is how updates reach them): set its capabilities as below, then republish it with the new file.
   - Otherwise publish `plate-compare.html` as a new artifact titled "Plate Compare", then set its capabilities as below.
   - The capabilities are exactly this, with `SWIGGY` and `ZOMATO` replaced by the two display names:

   ```json
   {"mcp": {"servers": [
     {"server": "SWIGGY", "tools": ["get_addresses", "search_restaurants", "search_menu", "get_restaurant_menu", "update_food_cart", "get_food_cart", "fetch_food_coupons", "apply_food_coupon", "get_food_orders", "get_food_order_details", "place_food_order", "track_food_order"]},
     {"server": "ZOMATO", "tools": ["get_saved_addresses_for_user", "get_restaurants_for_keyword", "get_menu_items_listing", "get_restaurant_menu_by_categories", "create_cart", "get_order_history", "checkout_cart", "get_order_tracking_info"]}
   ]}}
   ```

   - The capabilities are what let the page use the user's Swiggy and Zomato connectors. If your artifact tool can't set them in this session, say so plainly: the page will open but can't reach Swiggy or Zomato.

4. **Reply in two or three short lines:** the page is ready; open it, tap Allow when it asks to use Zomato and then Swiggy, and pick the delivery address the first time.

## Rules

- Never place an order from chat. Orders are placed only on the page, after the user taps Place order and confirms.
- If you can't save files in this conversation, tell the user that setup needs file creation turned on in their Claude settings.
- Pages that use connectors need a paid Claude plan.
