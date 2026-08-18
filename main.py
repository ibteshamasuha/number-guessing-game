import random
import time 

number = random.randint(1,100)

play_again = True
while play_again :

  attempts = 0

  print ("You are playing number-guessing game!")
  print()


  while 1 : 
    print("Please select the difficulty level:")
    print("1. Easy (10 chances)")
    print("2. Medium (5 chances)")
    print("3. Hard (3 chances)")

    print()
    choice = int(input("Enter your choice : "))
    limit = 0

    if(choice == 1) :
      print("Great! You hae selected the easy level.")
      limit=10
      break

    elif(choice == 2):
      print("Great! You hae selected the medium difficulty level.")
      limit = 5
      break

    elif(choice == 3):
      print("Great! You hae selected the hard difficulty level.")
      limit =  3
      break

    else :
      print("There are 3 options to choose! Choose again!")
      print()
      

  print()

  print("Let's start the game!")


  print()

  starting = time.time()

  while(attempts < limit) :
    guess = int (input ("Enter your guess : "))
    attempts += 1

    if(guess == number):
        print(f"Congratulations! You guessed the correct number in {attempts} attempts!")
        break

    elif(guess < number):
        print(f"Incorrect! The number is greater than {guess}.")

    else :
        print(f"The number is less than {guess}.")
        print()

  if(attempts == limit and guess!=number) :
      print(f"Game Over! The number was {number}.")

  ending = time.time()
  total_time = ending - starting
  print(f"Total time taken : {total_time: .2f} seconds.")
  print()

  temp = input("Do you want to play again? (y/n) : ")

  if(temp=="n") :
    play_again = False 

  
