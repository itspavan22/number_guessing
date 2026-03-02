import random
top_of_range=input("enter a number: ")

if top_of_range.isdigit():
    top_of_range=int(top_of_range)
    if top_of_range<=0:
        print("Please enter a number larger than 0 next time")
        quit()
else:
    print("please enter a number next time")
    quit()

r = random.randint(0,top_of_range)

score=0

while True:
    score+=1
    user_guess=input("make a guess: ")
    if user_guess.isdigit():
        user_guess=int(user_guess)
    else:
        print("enter a number next time!")
        continue
    if user_guess ==r:
        print("you are correct!!")
        break
    elif user_guess > r:
        print("you are above the number!")
    else:
        print("you are below the number!")
print("you got the right answer in "+str(score)+" guesses")