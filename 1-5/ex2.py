scores = [78, 45, 92, 61, 38, 85, 70]

passed = 0
fail = 0
highest = scores[0]
total = 0

for score in scores:
    if score >= 60:
        passed += 1
    else:
        fail += 1

    if score > highest:
        highest = score
    total += score

average = total / len(scores)

print(f"Passed: {passed}, Failed: {fail}")
print(f"Highest score: {highest}")
print(f"Average: {average}")