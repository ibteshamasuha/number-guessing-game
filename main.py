import random
import time 

number = random.randint(1,100)

easy_high_score = None
medium_high_score = None
hard_high_score = None


play_again = True
while play_again :

  attempts = 0

  print()

  print("------------------------------------------------------------")

  print ("----------You are playing number-guessing game!-------------")
  print("------------------------------------------------------------")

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
      print("Great! You have selected the easy level.")
      limit=10
      break

    elif(choice == 2):
      print("Great! You have selected the medium difficulty level.")
      limit = 5
      break

    elif(choice == 3):
      print("Great! You have selected the hard difficulty level.")
      limit =  3
      break

    else :
      print("There are 3 options to choose! Choose again!")
      print()
      

  print()

  print("Let's start the game!")


  print()

  starting = time.time()

  used = 0

  while(attempts < limit) :
    guess = (input ("Enter your guess or type 'hint': "))

    print()


    if(guess == "hint") :
      
      if(used == 0):

        range_size = random.randint(10,30)
        lower = max(1,number- range_size)
        upper = min(100 , number + range_size)

        print(f"Hint : The number is between {lower} and {upper}.")
        used += 1
        print()

      elif (used == 1):

        if(number % 2 == 0) :
          print("Hint : The number is even")
          print()
        else :
          print("Hint : The number is odd")
          print()

        used+=1

      else :
        print ("You have already used both hints.")
        print()

      continue

    
    
    attempts += 1
    guess = int(guess)

    if(guess == number):
        print(f"Congratulations! You guessed the correct number in {attempts} attempts!")
        break

    elif(guess < number):
        print(f"Incorrect! The number is greater than {guess}.")
        print()

    else :
        print(f"The number is less than {guess}.")
        print()

  if(attempts == limit and guess!=number) :
      print(f"Game Over! The number was {number}.")

  ending = time.time()
  total_time = ending - starting
  print(f"Total time taken : {total_time: .2f} seconds.")
  print()


  if choice == 1:
      if easy_high_score is None or attempts < easy_high_score:
          easy_high_score = attempts
          print("New high score!")
          print()

  elif choice == 2:
      if medium_high_score is None or attempts < medium_high_score:
          medium_high_score = attempts
          print("New high score!")
          print()

  elif choice == 3:
      if hard_high_score is None or attempts < hard_high_score:
          hard_high_score = attempts
          print("New high score!")
          print()
  
  temp = input("Do you want to play again? (y/n) : ")

  if(temp=="n") :
    play_again = False 

  
