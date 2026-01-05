'''print('Amigos! Iam practicing python programming')

print("Welcome😊")
print("This is a simple online calculator") 
print("where you can add, subtract, multiply, and more...")
number1 = int(input("Enter the first number you want to calculate: "))
number2 = int(input("Enter the second number...: "))
Operator = input(f"What do you want the calculator to do \nAdd '+' \nSubtract '-' \nMultiply '*' \nDivide '/' \nSquare of a number '^'\n: ")
if Operator == '+':
   add = number1+number2
   print(number1 , "+" , number2 , "=" , add)
elif Operator == '-':
   sub = number1 - number2
   print(number1 , "-" , number2 , "=" , sub)
elif Operator == '*':
   divide = number1/number2
   print(number1 , "/" , number2 , "=" , divide)
elif Operator == '/':
    multiply = number1*number2
    print(number1 , "✖️ " , number2 , "=" , multiply)
elif Operator == '^':
    expo = number1**number2
    print(number1 , "^" , number2 , "=" , expo)
else: 
    print("did not enter a correct arithemetic operator")

    week 2
Temp_Fahren = input(f"Enter the Temperature measured in fahrenheit: ")
celcius = ((Temp_Fahren-32)*9)/5
print("Temperature in degrees Celcius: ", celcius)

v = ['🫠', True, 54]
w = 23.86
x = "Hello"
y = False
z = 290
print(type(v))
print(type(w))
print(type(x))
print(type(y))
print(type(z))'''

'''print("Hello Dear 😊")
print(f"You just opened a programe that calculates area of triangles, rectangles and circle...")
Program = True
while Program: 
 type_area = input(f"What do you plan to calculate \n Area of a circle type-'1' \nArea of a triangle type-'2' \n Area of a rectangle type-'3' \n:")
#Area of a triangle
 if type_area == '1':
   radius = input(f"Enter the radius of the circle you want to calculate: ")
   if radius.isdigit():
      area = (pow(int(radius),2))*3.142
      print(f"The area of your circle which has radius {radius} is {area}")
   else:
      print(f"Sorry the radius hasto be a digit, Try again")
      continue
 elif type_area == '2':
   base = int(input(f"Enter the value of the base of the triangle you wan to calculate: "))
   height = int(input(f"Enter the value of the height of the triangle you want to calculate: "))
   area = (base*height)/2
   print(f"The area of your Triangle which has height {height} and base {base} = {area}")
 elif type_area == '3':
   breath = int(input(f"Enter the value of the breath of the rectangle you wan to calculate: "))
   length = int(input(f"Enter the value of the length of the rectangle you want to calculate: "))
   area = (breath*length)/2
   print(f"The area of your Rectangle which has length {length} and breath {breath} = {area}")
 print('---')
 decision = input(f"Would you like to use the programe again to calculate the areas (Yes/No)\n: ").lower()
 if decision == 'no':
         Program = False
 elif decision == 'yes':
    Program = True
    continue
 else:
    Program = False'''

#week 3
'''number = int(input("Enter any number of your choice: "))
if number >= 0 and number != 0:
   print(f"The number is a positive number")
elif number == 0:
   print(f"The number is 0")
elif number <= 0:
   print(f"The number is a negative number")'''

'''password = input(f"set your password: ")
def password_function(x,y):
 while len(x) < 8:
   print(f"Enter password has to be 8 characters")
   x = input(f"set your password: ")
   continue
 letters = x.strip()
 if letters in x:
   if letters.isupper() and letters.lower() and letters.isdigit() and letters in '!@#$%&*+_-:><,.=^~`':
      print(f"Your password is strong you are good to go🤭")
   elif letters.isupper() and letters.lower() and letters.isdigit() or letters in ".,":
      print(f"Your password is manageable, you are good to go🫠")
   elif letters.isupper() or letters.lower() and letters.isdigit():
      print(f"Your password is averagely good, you a may proceed")
   else:
      print(f"Your password is poor😔, Did advice you do use another password")

scores = []
GRADES = []
mean = True 
while mean:
  input_score = input("Enter your scores (when done type '0000'): ")
  if input_score.lower() == "0000":
    scores.pop()
    mean = False
  else:
     INT_SCORE = int(input_score)
     scores.append(INT_SCORE)
  
for score in scores:
      if score < 100 and score >= 70:
        alph = "A"
        GRADES.append(alph)

      elif score< 70 and score >= 60:
        alph = "B"
        GRADES.append(alph)

      elif score < 60 and score >= 50:
        alph = "C"
        GRADES.append(alph)
      
      elif score < 50 and score >= 45:
        alph = "D"
        GRADES.append(alph)

      elif score < 45 and score >= 40:
        alph = "E"
        GRADES.append(alph)

      else:
        alph = "F"
        GRADES.append(alph)
for score, grade in zip(scores, GRADES):
   print (f" {score} - {grade}")
print(f"\n")'''

#week 5
'''names_list = [] 
Score_list = []
while True:
 names = input(f"Enter your name (When there are no longer names, type 'Done'): ").lower()
 names_list.append(names)
 if names == 'done':
   names_list.pop()
   break
 Score = int(input(f"Enter your score: "))
 Score_list.append(Score)
print(f"The highest score is - {max(Score_list)}") #Highest score
total_Score = 0
amount_of_scores = 0
for scores in Score_list:
   total_Score += Score  
   amount_of_scores += 1
average_score = total_Score/amount_of_scores
print(f"The average score is - {average_score}")
print(f"The list of students are - {sorted(names_list)}")

#week 6
number = int(input(f"Enter any number: "))
list =[]
for numb in range(2,number+1):
    is_prime = True
    for i in range (2, numb):
        if numb%i == 0:
            is_prime = False
            break
        if is_prime:
            print(numb)

for num_set1 in range(2, 13):
 for num_set2 in range(2, 13):
        print(f"{num_set1} x {num_set2} = {num_set1 * num_set2}")

import random
correct_number = random.randint(1,100)
turns = 3
print(f"Welcome to guessnum 😊 \n A game program that is based on how well you can guess a random number😁")
while turns > 0:
 try:
    guessing_number = int(input(f"Enter any number: "))
    if correct_number == guessing_number:
        print(f"You guessed the number right🥳🤭")
        break
    turns -= 1
    print(f"Wrong Guess. Turns left: {turns}")
    hints = input(f"Do you want hints? (Yes/No): ").lower()
    if hints == 'yes':
     if guessing_number > correct_number:
        print(f"The number you typed is higher than the actual number")
     elif guessing_number < correct_number:
        print(f"The number you typed is lower than the actual number")
 except:
   print(f"This isn't even a number🙁")
   turns -= 1
else:
    print(f"Game Over! The number was: {correct_number}")

#week 7
def square_list():
   number_square_list = []
   while True:
      number_taken = input(f"Enter as many numbers as possible (type 'done' when you are done): ").lower()
      if number_taken ==  'done':
         break
      number_taken_square = int(number_taken)**2
      number_square_list.append(number_taken_square)
      for numb in number_square_list:
         print (numb)
square_list()

#week 7 number 2
adding_number = lambda a,b:a+b
print (adding_number(5,7))

square = lambda x:x**2
print(square(7))

print((lambda d,y : d*y)(34, 7)) ## no need to assign it to a variable, u can directly call it

sub = lambda e,g,a : a - g -e
print(sub(a = 309, e = 54, g =37))

base = lambda num,base, base_num = 10 : (num *base) / base_num
print(base(54, 6))

#the use of args in lambda #this allows u to enter as much argument(input) as possible
addition = lambda*args : sum(args)
print (addition(3289,3208,39,43,5,7,3,45))

higher_ord_fun = lambda j, fun : fun(j) / j #calling a lambda function inside a lambda function (nesting)
higher_ord_fun(20, lambda d: d*49) # 20 * 49 then divides it back by 20

using lambda statement to check if a number is even or odd, instead of using if and else statement
type_digit = lambda x : (x % 2 and 'odd' or 'even')
print(type_digit(983))

sub_string = lambda string : string in "I love Sharwama"
print(sub_string("food")) #what this function does is to check if the word(string) food (or any word) is in the stated set of word/words in the lambda function
# this would be FALSE because food is part of the sentence
print(sub_string("sharwama")) #this would be false because 's' is in capital in the function and we wrote lower case 's' (PYTHON IS CASE SENSITIVE)
print(sub_string("love")) # TRUE

#REDUCE IN LAMBDA
#INSTEAD OF USING FOR AND WHILE LOOP, WE CAN SUM ALL THE ELEMENT IN A LIST USING LAMBDA FUNCTIONS
from functools import reduce
celcius = [34,56,78,89]
sum_celcius = reduce((lambda x,y: x+y), celcius)
##what this does is to add every element together 
print(sum_celcius)

#NESTING A LAMBDA FUNCTION IN A DEF FUNCTION
def quadratic(a,b,c):
   return lambda x: a*x**2 + b*x +c 
f = quadratic(6,3,9) #quadratic(a,b,c)
print(f(7)) #lambda x=7 
#so that is 6*7**2 + 3*7 + 9

#SORTED IN LAMBDA FUNCTION
animals = ["whale","lion","dog", 'elephant','tiger']
sorting = sorted(animals, key = lambda x:x)
print(sorting)  #it rearranges it alphabetically

#map function + lambda function
#what this does, is that it lets the function make the same changes to every element in the list
#Example 1
num_list = [1,2,3,4,5]
double_the_num = list(map(lambda num: num*2, num_list))
print(double_the_num)
#Example 2
cube = map(lambda x: pow(x,3), num_list)
print(list(cube))  #note the difference
#Example 2 - MY ASSIGNMENT
celcius = [0,10,20,30,40]
fahrenheit = list(map(lambda cel, processing = 5 : (cel*processing)/9, celcius))
print(fahrenheit)

#filter function + lamba function
num_list = [39,47,29,18,383,129,30,10,58,94]
checking_greater = list(filter(lambda num : num > 30, num_list))
print(checking_greater)

# LAMBDA in a DEFINED FUNCTION
num_list = [39,47,29,18,383,129,30,10,58,94]
num = 100
checking_greater = list(filter(lambda num : num > 30, num_list))
print(checking_greater)

divide = list(filter(lambda num : (num% 4 == 0), num_list))
print(divide)'''

#week 10
hola = np.array
