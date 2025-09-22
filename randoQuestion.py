import random

print("Math questions now. There will be 5 questions :(")
print("and Your forced to do this [-_-]")

score = 0

for i in range(5):
    num1 = random.randint(1, 15)
    num2 = random.randint(1, 15)
    answer = int(input(f"Question {i+1}: What is {num1} * {num2}?"))
    if answer == num1 * num2:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The answer was{num1 * num2}")

print(f"You scored {score} out of 5 points.")

if score >= 4:
    print("..Not bad")
elif score >= 2:
    print("Too challenging huh?")
else:
    print(f"How did you score {score} LOL")


