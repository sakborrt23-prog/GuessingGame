import random
random.randint(1,100)

jackpot = random.randint(1,100)
guess = int (input("Enter your guess :"))
counter = 1
while guess != jackpot:
    if guess < jackpot :
        print ("Guess higher")
    else: 
        print ("Guess lower")



    guess = int (input("Enter your guess :"))
    counter += 1
       
print ("Congratulations ! You guessed it right.")
print ("You took", counter, "attempts to guess the number.")
print ("Hello")
print (2222)


