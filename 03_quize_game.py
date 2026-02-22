questions = [
    {
        "question": "Python kis type ki language hai?",
        "options": ["Compiled", "Interpreted", "Machine", "Assembly"],
        "answer": "Interpreted"
    },
    {
        "question": "Python ka creator kaun hai?",
        "options": ["Elon Musk", "Guido van Rossum", "Bill Gates", "Mark Zuckerberg"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "Python file ka extension kya hota hai?",
        "options": [".pt", ".pyt", ".py", ".python"],
        "answer": ".py"
    },
    {
        "question": "Loop ka use kis liye hota hai?",
        "options": ["Decision", "Repeat work", "Store data", "None"],
        "answer": "Repeat work"
    },
    {
        "question": "Python me data store karne ke liye kya use hota hai?",
        "options": ["Variable", "Loop", "Condition", "Function"],
        "answer": "Variable"
    }
]


score = 0

print(" Welcome to the Python Quiz Game!")
print("x-x-x-x-x-x-x-x-x-x-x-x-x-x-x")

for q in questions:
    print("\n" + q["question"])

    for i, option in enumerate(q["options"], start=1):
        print(f"{i}. {option}")

    choice = int(input("Enter your answer (1-4): "))

    if q["options"][choice - 1] == q["answer"]:
        print("✅ Correct!")
        score += 1
    else:
        print("❌ Wrong!")
        print("Correct answer:", q["answer"])

print("\n🎯 Quiz Completed!")
print("Your final score:", score, "/", len(questions))