
questions = [
    ("What comes next: 2, 4, 6, 8, ?", "10"),
    ("What is 5 × 6?", "30"),
    ("Which is different: Apple, Mango, Carrot, Banana?", "carrot"),
    ("What comes next: 1, 4, 9, 16, ?", "25"),
    ("How many sides does a hexagon have?", "6"),
    ("If A = 1, B = 2, what is D?", "4"),
    ("What comes next: 3, 6, 12, 24, ?", "48"),
    ("Which is heavier: 1 kg iron or 1 kg cotton?", "equal"),
    ("How many months have 28 days?", "12"),
    ("What is 100 divided by 4?", "25")
]

score = 0

print("===== IQ PRACTICE TEST =====")
print("Answer all 10 questions.\n")

for i, (question, answer) in enumerate(questions, 1):
    print(f"Q{i}. {question}")
    user_answer = input("Your answer: ").strip().lower()

    if user_answer == answer:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! Correct answer: {answer}\n")

print("============================")
print("Your score:", score, "/ 10")

if score >= 9:
    print("Excellent performance!")
elif score >= 7:
    print("Very good!")
elif score >= 5:
    print("Good effort!")
else:
    print("Keep practicing!")

print("============================")
print("Note: This is a practice quiz, not a standardized IQ test.")
