from question_engine import generate_questions
from speech_engine import record_answer
from emotion_detector import analyze_confidence
from answer_analyzer import evaluate_answer

role = input("Enter Role: ")
resume = open("resume.txt").read()

questions = generate_questions(role, resume)
print(questions)
answer = record_answer()
confidence = analyze_confidence()
feedback = evaluate_answer(questions, answer)

print("Confidence:", confidence)
print("Feedback:", feedback)