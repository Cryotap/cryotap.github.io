"""Writes rusting/owned.txt: who has paid for which cosmetic, according to Stripe."""
import base64
import hashlib
import json
import os
import re
import sys
import urllib.parse
import urllib.request

# bit order of crates/core/src/cosmetics.rs
BITS = {"tophat": 10, "mask": 11, "scarf": 12, "moth": 13, "frost": 14}


def stripe(path, params):
    url = "https://api.stripe.com/v1/" + path + "?" + urllib.parse.urlencode(params)
    token = base64.b64encode((os.environ["STRIPE_KEY"] + ":").encode()).decode()
    request = urllib.request.Request(url, headers={"Authorization": "Basic " + token})
    with urllib.request.urlopen(request, timeout=30) as reply:
        return json.load(reply)


def paid(session):
    if session.get("payment_status") != "paid":
        return False
    intent = session.get("payment_intent") or {}
    charge = intent.get("latest_charge") or {}
    return not (charge.get("refunded") or charge.get("disputed"))


def on_sale():
    with open("rusting/shop.txt") as shop:
        for line in shop:
            part = line.split()
            if len(part) == 4 and part[0] in BITS:
                yield part[0], part[3]


def main():
    owners = {}
    for name, link in on_sale():
        params = {"payment_link": link, "limit": 100, "expand[]": "data.payment_intent.latest_charge"}
        while True:
            page = stripe("checkout/sessions", params)
            for session in page["data"]:
                player = (session.get("client_reference_id") or "").lower()
                if re.fullmatch("[0-9a-f]{32}", player) and paid(session):
                    key = hashlib.sha256(player.encode()).hexdigest()
                    owners[key] = owners.get(key, 0) | 1 << BITS[name]
            if not page["has_more"]:
                break
            params["starting_after"] = page["data"][-1]["id"]
    # only reached when every request worked, so an outage never empties the list
    with open("rusting/owned.txt", "w") as out:
        out.writelines(f"{key} {mask}\n" for key, mask in sorted(owners.items()))


if __name__ == "__main__":
    if not os.environ.get("STRIPE_KEY"):
        sys.exit(0)
    main()
