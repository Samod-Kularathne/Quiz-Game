print("Welcome to my computer quiz!")

score = 0

playing = input("Do you want to play? ")

if playing != "yes":
    print("Okay, maybe next time!")
    exit()

print("Great! Let's play :) ")

# Question 1
answer = input("What does CPU stand for? ")
if answer == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The correct answer is 'central processing unit'.")

score = 0

# Question 2
answer = input("1. What does ROM stand for? ")
if answer.lower() == "read only memory":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect! The correct answer is 'read only memory'.\n")

# Question 3
answer = input("2. What does RAM stand for? ")
if answer.lower() == "random access memory":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect! The correct answer is 'random access memory'.\n")

# Question 4
answer = input("3. What does HTML stand for? ")
if answer.lower() == "hypertext markup language":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect! The correct answer is 'hypertext markup language'.\n")

# Question 5
answer = input("4. What does AI stand for? ")
if answer.lower() == "artificial intelligence":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect! The correct answer is 'artificial intelligence'.\n")

# Question 6
answer = input("5. What does GPU stand for? ")
if answer.lower() == "graphics processing unit":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect! The correct answer is 'graphics processing unit'.\n")

# Question 7
answer = input("6. What does SQL stand for? ")
if answer.lower() == "structured query language":
    print("Correct!\n")
    score += 1
else:
    print("Incorrect! The correct answer is 'structured query language'.\n")

# -------------------End of quiz-------------------

print("You've completed the quiz! Your final score is: ", score, "/7")
exit()
