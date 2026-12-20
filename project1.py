# Project 1: Student Grade Calculator Scenario:
#  Calculate a student's grade based on five subject marks. 
# Requirements: 1. Get marks for five subjects.
#  2. Calculate total and average.
#  3. If average is 90 or above, display Grade A. 
# 4. If average is 80 or above, display Grade B.
#  5. If average is 70 or above, display Grade C. 
# 6. If average is 50 or above, display Grade D.
#  7. Otherwise, display Fail. 
# 8. Check whether the student passed all subjects (each mark must be at least 35). 

# print("Student Grade Calculator")
# print("enter your marks for the following subjects")
# eng=int(input("English:"))
# maths=int(input("Maths:"))
# sci=int(input("Science:"))
# his=int(input("History:"))
# comp=int(input("ComputerScience:"))

# total= eng+maths+sci+his+comp
# print("Total :", total)

# avg=total/5
# print("Average :", avg)

# if avg>=90:
#     print("Grade A")
# elif avg>=80:
#     print("Grade B")
# elif avg>=70:
#     print("Grade C")
# elif avg>=50:
#     print("Grade D")
# else:
#     print("Grade F")

# if eng>=35 and maths>=35 and sci>=35 and his>=35 and comp>=35:
#     print("Student passed in all subjects")
# else:
#     print("Student did fail in these subjects :")

# if eng<35:
#     print("english:",  eng)
# if maths<35:
#     print("Maths:", maths)
# if sci<35:
#     print("Science", sci)
# if his<35:
#     print("History", his)
# if comp<35:
#     print("ComputerScience", comp)

# ---------------------------------------------------------\
# # Project 2: Electricity Bill Calculator Scenario: 
# Calculate an electricity bill based on units consumed. 
# Requirements:
#  1. Get the number of units consumed. 
# 2. Calculate the bill based on the following rates:
#        Units Rate Up to 100 ₹2 per unit 101–200 ₹3 per unit 201–300 ₹5 per unit Above 300 ₹7 per unit 
# 3. Add a fixed charge of ₹50.
#  4. Display the total bill. 

# print("Electricity Bill Calculator")
# unit=int(input("Enter the units consumed :"))
# if unit<=100:
#     rate=unit*2
# elif unit<=200:
#     rate=unit*3
# elif unit>300:
#     rate=unit*5
# else:
#     rate=unit*7

# print("Bill amount:", rate)
# print("fixed charge of 50 applies to the bill")
# print("Total bill:", rate+50)


# ---------------------------------------------------------------------------
# Project 3: ATM Withdrawal System Scenario:
#  Create a simple ATM withdrawal program. 
# Requirements: 
# 1. Set an initial balance of ₹10,000. 
# 2. Get the withdrawal amount. 
# 3. Check whether the amount is greater than zero. 
# 4. Check whether the amount is less than or equal to the balance. 
# 5. Check whether the withdrawal amount is a multiple of 100. 
# 6. If all conditions are satisfied, calculate the remaining balance. 
# 7. Otherwise, display an appropriate message. 

# print("ATM Withdrawal System")
# inibal=10000
# wamount=int(input("Enter the amount you would like to withdraw :"))
# if wamount>0 and wamount<=10000 and wamount%100==0:
#     bal=inibal-wamount
    
#     print("TRANSACTION INITIATED")
#     print("PROCESSING.........")
#     print("........................")
#     print("........................")
#     print(wamount,"withdrawn successfully")
#     print("REMAINING BALANCE:", bal)
#     print("TRANSACTION COMPLETED")
#     print("THANK YOU")
# else:
#     print("---------------ERROR-----------------")

#     if wamount <= 0:
#         print("Please enter an amount greater than zero")
#     elif wamount > inibal:
#         print("Insufficient balance")
#     elif wamount % 100 != 0:
#         print("Please enter an amount in multiples of 100")

# ----------------------------------------------------------------------
# Project 4: Shopping Discount Calculator Scenario: 
# Calculate discounts based on shopping amounts. 
# Requirements: 
# Shopping Amount Discount Below ₹1,000 ₹1,000–₹2,999 ₹3,000–₹4,999 0% 5% 10% ₹5,000 and above 20% 
# 1. Get the shopping amount. 
# 2. Calculate the discount. 
# 3. Calculate the final amount. 
# 4. Display the discount and final bill. 

# print("Shopping Discount Calculator")
# amount=float(input("Enter the shopping amount :"))
# if amount<1000:
#     dis=0
# elif amount<=2999:
#     dis=amount*5/100
# elif amount<=4999:
#     dis=amount*10/100
# else:
#     dis=amount*20/100
# print("Discount on this purchase:", dis)
# print("Final amount:", amount-dis)
# print("Thank you for shopping with us")

# ---------------------------------------------------------------

# Project 5: Age Eligibility Checker Scenario:
# Check eligibility based on age. 
# Requirements: 
# 1. Get the user's age. 
# 2. If age is below 13, display Child. 
# 3. If age is between 13 and 19, display Teenager. 
# 4. If age is between 20 and 59, display Adult. 
# 5. Otherwise, display Senior Citizen. 
# 6. Check whether the user is eligible to vote (age 18 or above).


# print("Age Eligibility Checker")

# age = int(input("Enter your age: "))

# if age < 13:
#     print("Category: Child")
# elif age <= 19:
#     print("Category: Teenager")
# elif age <= 59:
#     print("Category: Adult")
# else:
#     print("Category: Senior Citizen")

# if age >= 18:
#     print("Eligible to vote")
# else:
#     print("Not eligible to vote")

# -------------------------------------------------------

# Project 6: Number Analyzer Requirements: 
# 1. Get a number from the user. 
# 2. Check whether it is positive, negative, or zero. 
# 3. Check whether it is even or odd. 
# 4. Check whether it is divisible by both 5 and 10. 
# 5. Display all results. 


# print("Number Analyzer")

# num = int(input("Enter a number: "))

# if num > 0:
#     print("The number is a Positive number")
# elif num < 0:
#     print("The number is a Negative number")
# else:
#     print("The number is Zero")

# if num % 2 == 0:
#     print("The number is an Even number")
# else:
#     print("The number is an Odd number")

# if num % 5 == 0 and num % 10 == 0:
#     print("The number is divisible by both 5 and 10")
# else:
#     print("The number is not divisible by both 5 and 10")

# ---------------------------------------------------------------
# Project 7: Employee Salary Calculator Scenario:
# Calculate employee salary based on performance. 
# Requirements: 
# 1. Get employee basic salary. 
# 2. Get performance rating. 
# 3. If rating is 5, give 20% bonus. 
# 4. If rating is 4, give 15% bonus. 
# 5. If rating is 3, give 10% bonus. 
# 6. Otherwise, no bonus. 
# 7. Calculate final salary. 


# print("Employee Salary Calculator")

# salary = float(input("Enter the basic salary: "))
# rating = int(input("Enter the performance rating (1-5): "))

# if rating == 5:
#     bonus = salary * 20/100
# elif rating == 4:
#     bonus = salary * 15/100
# elif rating == 3:
#     bonus = salary * 10/100
# else:
#     bonus = 0

# print("---------------------------")

# print("Basic Salary:", salary)
# print("Performance Rating:", rating)
# print("Bonus:", bonus)

# final_salary = salary + bonus

# print("Final Salary:", final_salary)

# --------------------------------------------------
# Project 8: Login Validation System Scenario: 
# Check username and password. 
# Requirements: 
# 1. Store a username and password in variables. 
# 2. Get username and password from the user. 
# 3. Check whether both match. 
# 4. If both match, display Login Successful. 
# 5. Otherwise, display Invalid Username or Password. 


# print("Login Validation System")

# username = "admin"
# password = "admin123"

# user = input("Enter username: ")
# pwd = input("Enter password: ")

# if user == username and pwd == password:
#     print("Login Successful")
# else:
#     print("Invalid Username or Password")

# -------------------------------------------------------
# Project 9: Simple Calculator
# Requirements: 
# 1. Get two numbers. 
# 2. Get an operator (+, -, *, /). 
# 3. If the operator is +, perform addition. 
# 4. If the operator is -, perform subtraction. 
# 5. If the operator is *, perform multiplication. 
# 6. If the operator is /, perform division. 
# 7. If the operator is invalid, display Invalid Operator. 
# 8. Check division by zero before dividing. 


# print("Simple Calculator")

# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# op = input("Enter an operator (+, -, *, /): ")

# if op == "+":
#     print("Result:", num1 + num2)
# elif op == "-":
#     print("Result:", num1 - num2)
# elif op == "*":
#     print("Result:", num1 * num2)
# elif op == "/":
#     if num2 != 0:
#         print("Result:", num1 / num2)
#     else:
#         print("Cannot divide by zero")
# else:
#     print("Invalid Operator")

# ----------------------------------------------------------
# Project 10: Electricity Usage Checker 
# Requirements: 
# 1. Get electricity units. 
# 2. If units are below 100, display Low Usage. 
# 3. If units are between 100 and 300, display Medium Usage. 
# 4. If units are above 300, display High Usage. 
# 5. Check whether units are divisible by 2 and 5. 


# print("Electricity Usage Checker")

# units = int(input("Enter electricity units: "))

# if units < 100:
#     print("Low Usage")
# elif units <= 300:
#     print("Medium Usage")
# else:
#     print("High Usage")

# if units % 2 == 0 and units % 5 == 0:
#     print("Units are divisible by both 2 and 5")
# else:
#     print("Units are not divisible by both 2 and 5")






