import random
import time

def create_question(min_num, max_num):
    num1 = random.randint(min_num, max_num)
    num2 = random.randint(min_num, max_num)
    operator =random.choice(['+', '-'])
    return f"{num1} {operator} {num2}"

def ask_question(question):
    start_time = time.time()
    user_answer = int(input(f"What is {question}?"))
    end_time = time.time()

    elapsed_time = int(end_time - start_time)
    correct_answer =eval(question)

    is_correct = (user_answer == correct_answer)
    return (is_correct, elapsed_time)

print ("Welcome to Isuri's Maths Test!")

print("Select a difficulty:")
print("1) Easy")
print("2) Medium")
print("3) Hard")

while True:
    choice =input (">").strip()
    if choice == "1":
        print("Easy mode selected!")
        questions = 5
        max_num =10
        break
    elif choice == "2":
        print("Medium mode selected!")
        questions = 10
        max_num = 20
        break
    elif choice == "3":
        print("Hard mode selected")
        questions = 15
        max_num =50
        break
    else:
        print("Invalid choice! Enter 1,2 or 3.")

score = 0

results =[]
correc_answer = 0
total_time = 0

for q in range ( 1, questions +1):
    print(f"\nScore: {score}")
    print(f"Question {q} of {questions}")

    if q == questions:
        print("Challenge question!")
        question = create_question(max_num, max_num * 2)
    else:
        question =create_question(max_num // 2, max_num)

    correct, elapsed = ask_question(question)

    if correct:
        points = max(1,10 - elapsed)
        score += points
        correc_answer += 1
        print(f"Correct! You answered in {elapsed} seconds. +{points} awarded.")
    else:
        points = 0
        print(f"Incorrect. You answered {elapsed} seconds. No points awarded.")

    total_time += elapsed
    results.append ((q,question,correct, elapsed,points))

print("\n Results:")
print(f"Final Score: {score}")
percentage = (correc_answer / questions) * 100
print(f"Correct:({percentage:.1f}%)")
average_time = total_time / questions if questions > 0 else 0
print(f"Average Time: {average_time:.1f} seconds")


print("\nBreakdown:")
print(f"{'Question':<10}{'Correct':<10}{'Time':<5}")
print(f"{'-'*8:<10}{'-'*7:<10}{'-'*4:<5}")

for (q, question, correct, elapsed, points) in results:
    correct_text = "Yes" if correct else "No"
    print(f"{q:<10}{correct_text:<10}{elapsed}s")
 


    


