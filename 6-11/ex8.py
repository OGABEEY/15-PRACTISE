words = {
    "olma": "apple",
    "kitob": "book",
    "quyosh": "sun",
    "daryo": "river"
}

answers = {
    "olma": "apple",
    "kitob": "notebook",
    "quyosh": "sun",
    "daryo": "sea"
}

score = 0
total = len(words)

for uz_word, correct_en in words.items():
    user_ans = answers.get(uz_word, "")

    if user_ans == correct_en:
        score += 1
        print(f"{uz_word} -> {user_ans} ✓")
    else:
        print(f"{uz_word} -> {user_ans} ✗ (correct: {correct_en})")

percentage = round((score / total) * 100)
print(f"Score: {score}/{total} ({percentage}%)")