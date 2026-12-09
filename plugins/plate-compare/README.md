# Plate Compare

Compare Swiggy and Zomato for the same food order, inside Claude. Search a restaurant or dish, build your cart once, and see the final bill on both apps side by side: item total, platform fee, taxes, packaging, delivery and the best coupon. Then open the cheaper app, or place a UPI or cash order right from the page.

## Set up (about 3 minutes)

You need a paid Claude plan (Pro or Max is fine) and your own Swiggy and Zomato accounts.

1. In Claude, open **Customize → Plugins → Add → Add marketplace** and paste `naxsh/plate-compare`. Then add **Plate Compare** from the list.
2. Open the plugin's **Connectors** tab. Add and connect **Swiggy** and **Zomato** (phone number + OTP for each).
3. In a new chat, say **set up food compare**. Claude puts a Plate Compare page in your account. Open it, tap **Allow**, and pick your delivery address.

To get a newer version of the page later, say **update plate compare**.

In Claude Code: `/plugin install plate-compare --marketplace naxsh/plate-compare`

## What it can't do

- Card and bank offers aren't visible through Swiggy's and Zomato's connectors. To pay by card, open the app from the page and pay there.
- Swiggy carts built here don't show up in the Swiggy app. The page opens the restaurant in Swiggy and gives you the coupon code to copy.

## Data

The page talks only to your own Swiggy and Zomato accounts, through your Claude connectors. It stores your chosen delivery address in your browser. To load faster, Claude keeps recent Swiggy and Zomato answers for this page for up to a day. Orders are placed only when you tap Place order and confirm.

Not affiliated with Swiggy or Zomato. For personal use.
