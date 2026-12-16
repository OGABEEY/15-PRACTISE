def fare(km, minutes, is_night):
    total = 5000 + (km * 2000) + (minutes * 300)

    if is_night:
        total *= 1.5

    return round(total, -2)


rides = [
    (7, 18, False),
    (12, 25, True),
    (3, 9, False)
]

for i in range(len(rides)):
    km, minutes, is_night = rides[i]
    cost = fare(km, minutes, is_night)
    period = "night" if is_night else "day"
    print(f"Ride {i + 1}: {km} km, {minutes} min, {period} -> {int(cost)} so'm")