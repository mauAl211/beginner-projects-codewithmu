import sys
print("Welcome to Questionaire Amigo there will be a series of questions!")
user = input("If you wish to continue answer 'yes' if not please answer'no'")

if user.lower() == "yes":
    print("You will be answering 5 questions ready? Do not search up answers.")

elif user.lower() == "no":
    sys.exit("Goodbye!")
else:
    print("I did not understand what you said my friend")
    sys.exit()

score = 0

answer = int(input("How much days are there in a year?"))
if answer == 365:
    print("correct 1 point. Next question:")
    score += 1
else:
    print("Incorrect the answer was 365. Next question:")

answer2 = input("Who were the first people in Australia?")
if answer2 == 'aboriginal':
    print("correct 1 point. Next question:")
    score += 1
else:
    print("Incorrect the answer was aboriginal. Next question:")

answer3 = input("What sport involves car driving at high speed?")
if answer3 == 'nascar':
    print("correct 1 point. Next question:")
    score += 1
else:
    print("Incorrect the answer was nascar. Next question:")

answer4 = input("What is the elemental symbol for gold?")
if answer4 == 'Au':
    print("correct 1 point. Next question:")
    score += 1
else:
    print("Incorrect the answer was Au with a capital a. Next question:")

answer5 = input("What is piercing when it is scattered but pleasant when organised?")
if answer5 == 'music':
    print("Correct good guess 1 point.")
    score += 1
else:
    print("Incorrect")

print(f"You scored {score} out of 5 points")

if score >= 4:
    print("Wow your pretty smart!")

elif score >= 2:
    print("Still a pretty good job")

else:
    print("maybe next time lil bro 0-0")





