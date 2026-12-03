"""Price a proposal from an approved package list."""
from __future__ import annotations

def quote(requirements: list[dict], packages: dict) -> dict:
    if not requirements:
        raise ValueError("a quote needs at least one line")
    lines = []
    for item in requirements:
        package = packages.get(item["package"])
        qty = int(item["qty"])
        if package is None:
            raise ValueError(f"unknown package {item['package']}")
        if qty < 1:
            raise ValueError("quantity must be at least 1")
        amount = package["price"] * qty
        lines.append({"package": item["package"], "name": package["name"], "qty": qty, "price": package["price"], "amount": amount})
    return {"lines": lines, "total": sum(line["amount"] for line in lines)}

def main() -> None:
    print(quote([{"package": "site", "qty": 2}], {"site": {"name": "Website", "price": 2500}})["total"])

if __name__ == "__main__":
    main()
