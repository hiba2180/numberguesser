import random

try:
    a = int(input("Type a number: "))

    if a<=0:
        print("Please enter a number larger than zero")
        quit()

    else:
        random_number = random.randint(0,a)
        guess = 0

        while True:
            try:
                
                
                user_guess = int(input("make a guess: "))
                guess+=1
                if user_guess == random_number:
                    print("wohoo, You got it correct!")
                    print("you got", guess , "guesses to make it correct!")
                    break
                
                else:
                    print("oops, incorrect.Try again.")    
                
            except ValueError:
                print(f"Please enter a number between 0 and {a}")

except ValueError:
    print("Please enter a valid input ")    

