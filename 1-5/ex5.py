temps = [-2, 1, 4, 3, -1, 0, 5]

warmest_temp = temps[0]
warmest_day = 1

coldest_temp = temps[0]
coldest_day = 1

below_zero = 0
above_zero = []

for i in range(len(temps)):
    temp = temps[i]
    day = i + 1


    if temp > warmest_temp:
        warmest_temp = temp
        warmest_day = day


    if temp < coldest_temp:
        coldest_temp = temp
        coldest_day = day


    if temp < 0:
        below_zero += 1
    elif temp > 0:
        above_zero.append(temp)

print(f"Warmest: day {warmest_day} ({warmest_temp}°C), Coldest: day {coldest_day} ({coldest_temp}°C)")
print(f"Days below zero: {below_zero}")
print(f"Above zero: {above_zero}")