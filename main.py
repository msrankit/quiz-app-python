questions = [
 {
 "question": "What is the capital of France?",
 "options": {"A": "Berlin", "B": "Madrid", "C": "Paris", "D": "Rome "answer": "C"
 },
 # ... more questions
]
def run_quiz(questions):
 score = 0
 total_questions = len(questions)
 for q_data in questions:
 print(f"\n{q_data['question']}")
 for option, text in q_data['options'].items():
 print(f"{option}: {text}")
r (A, B, C, D): ").upper()
 if user_answer == q_data['answer']:
 print("Correct!")
 score += 1
 else:
 print(f"Wrong! The correct answer was {q_data['answer']}.")
 print(f"\nQuiz finished! Your score: {score}/{total_questions
