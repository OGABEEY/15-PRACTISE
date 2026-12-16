products = ["tomatoes", "beef", "rice", "bread", "apples"]
prices = [12000, 95000, 18000, 4000, 15000]

total = 0
max_price = prices[0]
expensive = products[0]
cheap = []

for i in range(len(products)):
    product = products[i]
    price = prices[i]

    print(f"Product: {product}, Price: {price}")
    total += price

    if price > max_price:
        max_price = price
        expensive = product

    if price < 20000:
        cheap.append(product)

print(f"Total: {total} so'm")
print(f"Expensive: {expensive}")
print(f"Under 20000: {cheap}")