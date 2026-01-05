# first work - simple
#while True:
  #user_entering = input("Enter any  number: ")
  #if user_entering.isdigit():
    #print(f"you will be {user_entering} years old in 10 years time")
    #break
  #else:
    #print(f"Enter a valid age in digits not words")

# second work - medium-simple
'''
number_list = []
first_numbers = 0
print(f"Welcome to smallculator😊 \nwhere we do small mathematical calculation")
while True:
    user_arithemetic_operator = int(input(f"Enter what you want to do \n Enter 1 for addition \n 2 for subtraction \n 3 for division \n 4 for multiplication\n:"))
    if user_arithemetic_operator == 1:
        first_numbers = int(input(f"Enter the first number you want to add: "))
        while True:
          number_ADD = input(f"Enter the number you want to add to the first number you entered (when done type 'done'): ").lower()
          number_list.append(number_ADD)
          if number_ADD == 'done':
             number_list.pop()
             break
        try: 
         for number in number_list:
           print(F"{first_numbers} ➕\t{number} = ")
           first_numbers += int(number)
           print(first_numbers)
        except:
           print(ValueError)
           mistake = input(f"Did you make a mistake: ").lower()
           if mistake =='no':
             print(f"OK 🙃, Goodbye hope to see you again")
             break
           else:
             first_numbers = 0
             number_list=[]
        
    elif user_arithemetic_operator == 2:
        first_numbers = int(input(f"Enter the number you want to subtract from: "))
        while True:
          number_SUB = input(f"Enter the number you want to subtract from the first number you typed (when done type 'done'): ").lower()
          number_list.append(number_SUB)
          if number_SUB == 'done':
             number_list.pop()
             break
        try:
          for number in number_list:
           print(F"{first_numbers} ➖\t{number} = ")
           first_numbers -= int(number)
           print(first_numbers)
        except:
           print(ValueError)
           mistake = input(f"Did you make a mistake: ").lower()
           if mistake =='no':
             print(f"OK 🙃, Goodbye hope to see you again")
             break
           else:
             first_numbers = 0
             number_list=[]
    elif user_arithemetic_operator == 3:
        first_numbers = int(input(f"Enter the number you want to divide from: "))
        while True:
          number_DIV = input(f"Enter the number you want to divide from the first number you typed (when done type 'done'): ").lower()
          number_list.append(number_DIV)
          if number_DIV == 'done':
             number_list.pop()
             break
        try:
           for number in number_list:
                print(F"{first_numbers} ➗\t{number} = ")
                first_numbers /= int(number)
                print(first_numbers)
        except ZeroDivisionError:
                print(ZeroDivisionError)
        except ValueError:
           print(ValueError)
           mistake = input(f"Did you make a mistake: ").lower()
           if mistake =='no':
             print(f"OK 🙃, Goodbye hope to see you again")
             break
           else:
             first_numbers = 0
             number_list=[]

    elif user_arithemetic_operator == 4:
        first_numbers = int(input(f"Enter the number you want to multiply from: "))
        while True:
          number_MUL = input(f"Enter the number you want to multiply (when done type 'done'): ").lower()
          number_list.append(number_MUL)
          if number_MUL == 'done':
             number_list.pop()
             break
        try: 
         for number in number_list:
            print(F"{first_numbers} ✖️\t{number} = ")
            first_numbers *= int(number)
            print(first_numbers)
        except:
           print(ValueError)
           mistake = input(f"Did you make a mistake: ").lower()
           if mistake =='no':
             print(f"OK 🙃, Goodbye hope to see you again")
             break
           else:
             first_numbers = 0
             number_list=[]

    else:
       print(f"Enter a correct option number")
    
    calculation_repeat = input(f"Do you want to do another calculation: ").lower()
    if calculation_repeat =='no':
       print(f"OK 🙃, Goodbye hope to see you again")
       break
    else:
       first_numbers = 0
       number_list=[]
       '''

#wrong one
#now corrected
'''
number_of_seats = 100
amount_made = 0

booking = {}
citizen = 'america'
Nationality_user = []
while True:
 Name= input(f"Enter your full name (when done type 'done'): ").lower()
 if Name == 'done':
   break
 while True:
   Nationality = input(f"You are citizens of which country or countries? \n (when done type 'done')\n: ").lower()
   if Nationality == 'done':
    break
   Nationality_user.append(Nationality)
 if citizen in Nationality_user:
    age = int(input(f"Enter your age: "))
    if age >= 18:
      booking["name"] = Name.upper()
      booking["age"] = age
      booking["Nationality"] = Nationality_user
      number_ticket = int(input(f"Enter the amount of ticket you want to buy: "))
      if number_of_seats >= number_ticket:
        print (f"Ok so each ticket is $1000\nwould you like to proceed wth the payment: ")
        payment_option = input("YES or NO: ").upper()
        if payment_option == 'YES':
          cost = 1000*number_ticket
          print(f" So you would be paying {cost}")
          print(f"Wait... we are deducting {cost}\n {booking['name']} has been successfully Paid {1000*number_ticket}")
          amount_made += cost
          number_of_seats -= number_of_seats
          print(f"--- SESSION CLOSED ---")
          print(f"Total amount made: ${amount_made}")
          print(f"Seats remaining: {number_of_seats}")
          break
        else:
          print("Booking cancelled.")
          break
      else:
        print(f"Sorry, only {number_of_seats} seats are left!")
        break
    else:
     print("You need to be 18 years old to book a flight.")
     break
 else:
   print("Sorry, only citizens of America can book this flight.")
   break
 '''

#NOT YET DONE AT ALL, CHECK THE PHONE FOR THE WORK
#TRAFFIC LIGHT SIMULATION
'''
traffic_colours = ["Green","yellow","red" ]
index = 0
for colours in traffic_colours:
    if index == 0:
        print(f"Green Light - cars can move!")
    elif index == 1:
        print(f"Yellow Light - slow down!")
    else:
        print(f"Red Light - STOP!")
'''
'''
#ATM-style Mini Game
import random
guess_word = random.randint(1,20)
inputs = []

def guess_game():
   while len(inputs) < 4:
    try:
     user_words = int(input("Enter any number: "))
     if user_words > guess_word:
       print("Too high\nTry again")
     elif user_words < guess_word:
       print("Too Low\nTry again")
     else:
       print("Correct! You win🥳")
       break  
    except ValueError:
      print("That is NOT A NUMBER \nEnter numbers only🙂")
      djdjd = len(inputs)
      djdjd -= 1
   else:
    print(f"Game Over😔, the number is {guess_word}")
   while True:
    try: 
     go_again = int(input("do you want to start the game all over again? \n press 1 for yes \npress 2 for No \n:"))
     if go_again == 1:
      guess_game()
     elif go_again == 2:
      break
    except ValueError:
      print("Enter a valid number option: ")
     

print("Hello \nWelcome to GUESSNUM game")
decisions = input("If you are ready type Yes(If not NO): ").lower()
if decisions == 'yes':
  guess_game()
else:
    print("Why are you here then🙂")
'''
