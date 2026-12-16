def convert(amount_usd, rate):
    return amount_usd * rate

def convert_back(amount_uzs, rate):
    return round(amount_uzs / rate, 2)

today_rate = 12650
customers = [("Umid", 100), ("Sevara", 250), ("Botir", 40)]

for name, usd in customers:
    uzs = convert(usd, today_rate)
    print(f"{name}: {usd} USD = {uzs} so'm")
