from studybuddy.chains import make_flashcards, make_quiz

# Choose a topic
topic = "Artificial Intelligence"

# Generate Flashcards
print("\n--- FLASHCARDS ---")
flashcards = make_flashcards(topic)
print(flashcards)

# Generate Quiz
print("\n--- QUIZ ---")
quiz = make_quiz(topic)
print(quiz)