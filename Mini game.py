#grade=float(input("Enter your grade: "))
#if grade >= 70 :
#    print("Grade A")
#elif grade >= 60 :
#    print("Grade B")
#elif grade >= 50 :
#    print("Grade C")  
#elif grade >= 40 :
#    print("Grade D")    
#else :
#    print("Fail")      
#    
#    
#    
#    
#Attendace=float(input("Enter your attendace  "))
#if Attendace < 75 :
#    print("Failed")
#else :
#    print("Pass")    
#    
#sex=input("What is your sex? ")
#if True :
#    print("Weldone bro")


#or i in range(5) :
#    print("Michael israel")
#acc=100000
#Item= (input("item to purchase: "))
#price=float(input("Amount "))
#balance= acc - price
#if price > acc :
#    print("insufficient funds ------",acc)
#elif price <= acc :
#  print("item purchased")
#  print("Balance=",balance)

#number=float(input("Put a number you want to mutiply "))
#print("-----Mutiplication Table for number",number,"------")

#for i in range(1,13) :
#  result=number*i
#  print( number,"×", i ,"=", result)


#secret_number=12

#while true:
#  Guess_number=float(input("Guess the number "))
#    
#    if Guess_number > secret_number:
#         print("Thats too high")
#         
#         
#    elif Guess_number < secret_number:
#       print("That was almost close!")
#else :
#  print("Congratulations")  
#  print("You have won!")
  

#import random

#Guess_number=random.randint(1,13)
#while True:
#    Guess_number = float(input("Guess the number: "))

#    if Guess_number > secret_number:
#        print("That's too high!")

#    elif Guess_number < secret_number:
#        print("That was almost close!")

#    else:
#        print("Congratulations!")
#        print("You have won!")
#        break


import random

# Generate a random number between 1 and 10
secret_number = random.randint(1, 10)

guess = 0

print("=====WELCOME TO MICHAEAL NUMBER GUESSING GAME!=======")
print("∆Guess a number between 1 and 10.∆")

# Keep asking until the player gets it right
while guess != secret_number:

    guess = int(input("Guess the number: "))

    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("Congratulations Champ!")
        print("====YOU WON===")
