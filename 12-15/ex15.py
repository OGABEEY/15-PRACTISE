stock = {
    "cola": {"price": 10000, "qty": 24},
    "pepsi": {"price": 9500, "qty": 0},
    "suv": {"price": 2000, "qty": 150}
}

def sell(name, qty):
    if name not in stock:
        print(f"Product '{name}' not found")
        return

    available = stock[name]["qty"]
    if available >= qty:
        stock[name]["qty"] -= qty
        print(f"Sold {qty} {name}")
    else:
        print(f"Cannot sell {qty} {name} - only {available} left")

def restock(name, qty):
    if name in stock:
        stock[name]["qty"] += qty
        print(f"Restocked {name} +{qty}")
    else:
        print(f"Product '{name}' not found")

def report():
    print("--- INVENTORY ---")
    total_value = 0

    for name, info in stock.items():
        price = info["price"]
        qty = info["qty"]
        item_value = price * qty
        total_value += item_value

        status = " [OUT OF STOCK]" if qty == 0 else ""
        print(f"{name}: {qty} pcs x {price} = {item_value}{status}")

    print(f"Total value: {total_value} so'm")


sell("cola", 2)
sell("pepsi", 5)
restock("pepsi", 12)
report()