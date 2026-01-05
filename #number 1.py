#number 1
print("Welcome😊")
print("This is a simple online calculator") 
print("where you can add, subtract, multiply, and more...")
number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))

add = number1+number2
sub = number1 - number2
divide = number1/number2
multiply = number1*number2
expo = number1**number2

print(number1 , "+" , number2 , "=" , add)
print(number1 , "-" , number2 , "=" , sub)
print(number1 , "/" , number2 , "=" , divide)
print(number1 , "✖️ " , number2 , "=" , multiply)
print(number1 , "^" , number2 , "=" , expo)

#number 2
print("Welcome😊")
print("This is an BMI calculating machine")
print("By the way, BMI stands for Body Mass Index")
print("Answer the following question below to find your BMI")
weight = int(input("Enter your weight that is n KILOGRAMS: "))
height = int(input("Enter your height that is in Meters: "))
height_square = height**2
BMI = weight/height_square
print("your Body Mass Index (BMI) is" , BMI)

#Number 3
Temp_Fahren = 56
conversion1 = (Temp_Fahren-32)
conversion2 = conversion1*5
celcius = conversion2/9
print("Temperature in degrees Celcius: ", celcius)

#number 4
distance = 1230
conversion = distance*1.609
print(distance,"is",conversion,"in Kilometers")

#number 5
acc = -9.81
time = 10
vel = 0
initial_position = 0
Formula = 0.5*acc*(time**2) + vel*time + initial_position
print("Th position of the falling object is",Formula)

#number 6
a = 5
b = 20
c = 10
import math
processing = math.sqrt((b**2)-(4*a*c))
x1 = (-b+processing)/(2*a)
x2 = (-b-processing)/(2*a)
print("The roots of the first equation are", x1 , "and" , x2 )

a = 1
b = 2
c = 1
processing = math.sqrt((b**2)-(4*a*c))
x1 = (-b+processing)/(2*a)
x2 = (-b-processing)/(2*a)
print("The roots of the second equation are", x1 , "and" , x2 )

a = 5
b = 8
c = 3
processing = math.sqrt((b**2)-(4*a*c))
x1 = (-b+processing)/(2*a)
x2 = (-b-processing)/(2*a)
print("The roots of the third equation are", x1, "and" , x2 )

#number 7 
First_Name = input("Enter your first name: ") 
Last_Name = input("Enter your last  name: ")
birth_year = int(input("Enter your year of birth (E.G. 2008,1987): ")) 
nextofkin =  input("who is your next of kin: ") 
address = input("Enter your Residence address: ")

retire_year = birth_year+65
Gross_salary = 100000.0
Tax_rate = 0.125
Pension_Rate = 0.075
Health_Rate = 0.05
Housing_Rate = 0.05
Tax_deduction = Gross_salary*Tax_rate
Pension_Deduction = Gross_salary*Pension_Rate
Health_Deduction = Gross_salary*Health_Rate
Housing_Deduction = Gross_salary*Housing_Rate

Net_pay = Gross_salary - (Tax_deduction + Health_Deduction + Housing_Deduction + Pension_Deduction)

print("Huge Congratulations on joining KolesSolution " + First_Name + Last_Name)

print("Details about your year of retirement and monnthly salary package:  ")
print("year of retirement: ", retire_year)
print("Monthly gross Salary: ", Gross_salary, "Naira")
print("Monthly deduction goes as follows: ")
print("Tax Deduction of ", (Tax_rate*100),"%: ",Tax_deduction)
print("Pension contribution of ",(Pension_Rate*100),"%: ",Pension_Deduction)
print("Health Insurance of ",(Health_Rate*100),"%: ",Health_Deduction)
print("Housing contribution of ",(Housing_Rate*100),"%: ",Housing_Deduction)
print("Monthly Net Salary: ",Net_pay,"Naira")

#number 8
total_days = 1329
years = total_days// 365
weeks = (total_days % 365)//7
days = (total_days%365)%7
print("Number of Days: ", total_days)
print("Years: ",years)
print("weeks: ",weeks)
print("Days: ",days)

#number 9
print("          *")
print()
print()
print("      *      *")
print()
print()
print("  *              *")
print()
print("********************")
print()
print("*                  *")
print()
print("*                  *")
print()
print("*                  *")
print()
print("*                  *")
print()
print("*                  *")
print()
print("*                  *")
print()
print("********************")

print("     *")
print()
print("   *   *")
print()
print(" *       *")
print()
print("**********")
print("|        |")
print("|        |")
print("|        |")
print("|    ****|")
print("|    *  *|")
print("|    *  *|")
print("|    ****|")
print("|        |")
print("|        |")
print("**********")