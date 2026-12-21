"""Seed fictional offers through authenticated APIs in the isolated local demo.

No third-party packages, external HTTP requests, fixed credentials or DB writes.
"""
import getpass
import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8081"
PREFIX = "CouponHub Demo "
OFFERS = [
    ("Cafe", "FoodDelivery", "Food", "DEMOCAFE20", "Percentage", 20, 300, 100),
    ("Market", "Grocery", "Grocery", "DEMOMARKET50", "Flat", 50, 500, None),
    ("Shop", "Shopping", "Shopping", "DEMOSHOP15", "Percentage", 15, 800, 200),
    ("Cafe", "FoodDelivery", "Food", "DEMODELIVERY", "FreeDelivery", 0, 250, None),
]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


# Ignore environment proxies and refuse redirects (credentials stay on loopback).
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())


def request(method, path, payload=None, token=None):
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    try:
        with OPENER.open(req, timeout=15) as response:
            raw = response.read()
            return json.loads(raw) if raw else None
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"{method} {path}: HTTP {exc.code}") from None


def seed(token):
    brands = {b["name"]: b["id"] for b in request("GET", "/api/brands", token=token)}
    coupons = request("GET", "/api/coupons", token=token)
    existing = {(c["brandId"], c["couponCode"]) for c in coupons}
    for name, brand_category, category, code, kind, value, minimum, maximum in OFFERS:
        name = PREFIX + name
        if name not in brands:
            brand = request("POST", "/api/brands",
                            {"name": name, "category": brand_category}, token)
            brands[name] = brand["id"]
        brand_id = brands[name]
        if (brand_id, code) in existing:
            print(f"Skipping existing {code}; no changes made.")
            continue
        coupon = request("POST", "/api/coupons", {
            "brandId": brand_id, "couponCode": code,
            "description": "FICTIONAL DEMO ONLY - not redeemable at any merchant.",
            "category": category, "discountType": kind, "discountValue": value,
            "minimumOrderAmount": minimum, "maximumDiscount": maximum,
            "expiryDate": None, "couponSource": "Manual",
        }, token)
        request("POST", f"/api/coupons/{coupon['id']}/publish", token=token)
        existing.add((brand_id, code))
        print(f"Published fictional offer {code}.")


def main():
    print("Use ONLY the standalone compose.demo.yaml project on port 8081.")
    if input("Type couponhub-demo to confirm: ").strip() != "couponhub-demo":
        raise SystemExit("Cancelled without requests.")
    request("GET", "/health/ready")
    email = input("Demo administrator email: ").strip()
    password = getpass.getpass("Demo administrator password: ")
    session = request("POST", "/api/account/login", {"email": email, "password": password})
    token = session["accessToken"]
    try:
        if not session.get("isAdmin"):
            raise SystemExit("Administrator required; no offers created.")
        seed(token)
    finally:
        request("POST", "/api/account/logout", token=token)


if __name__ == "__main__":
    main()
