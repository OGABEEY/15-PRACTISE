questions = [
    {
        "q": "Capital of Uzbekistan?",
        "options": ["Samarkand", "Tashkent", "Bukhara"],
        "correct": 1
    },
    {
        "q": "2 + 2 * 2 = ?",
        "options": ["4", "6", "8"],
        "correct": 1
    },
    {
        "q": "Largest planet?",
        "options": ["Mars", "Jupiter", "Saturn"],
        "correct": 1
    },
    {
        "q": "Year Amir Temur was born?",
        "options": ["1336", "1405", "1370"],
        "correct": 0
    }
]

player_answers = [1, 2, 1, 0]

def play(questions, answers):
    score = 0
    total = len(questions)

    for i in range(total):
        item = questions[i]
        user_idx = answers[i]
        correct_idx = item["correct"]

        user_choice = item["options"][user_idx]
        correct_choice = item["options"][correct_idx]

        if user_idx == correct_idx:
            score += 1
            print(f"Q{i + 1}: {item['q']} -> {user_choice} ✓")
        else:
            print(f"Q{i + 1}: {item['q']} -> {user_choice} ✗ (correct: {correct_choice})")

    percent = round((score / total) * 100)

    if percent == 100:
        verdict = "Champion!"
    elif percent >= 50:
        verdict = "Not bad"
    else:
        verdict = "Read more books"

    print(f"Result: {score}/{total} ({percent}%) - {verdict}")

play(questions, player_answers)