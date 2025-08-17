#creating variables - it's like putting lables on boxes!
name = "Humayra"   # string Variable
Name = "Soha"
age = 20   # string variable
height = 5.5  # float variable
is_student = False   # boolean variable


# Printing variables
print("Name:",name)
print("Age:",age)
print("Height:",height)
print("Is Student:",is_student)

#variables can be updated
age = age + 1  # or age += 1
print("Original age:",age)

age = age - 1  # or age -= 1
print("After age:",age)

# Multiple assignment
x, y, z = 10, 20, 30
print(f"x={x}, y={y}, z={z}")

# (1).int - Whole numbers
# (2). float - Decimal numbers
# (3). str - text/strings
# (4). bool - true/ false values


#Integer (int) - whole number
students_count = 30
temperature = -5

print("Students count:", students_count, "Type:",type(students_count) )
print("Temperature:", temperature, "Type:", type(temperature))

# Float - decimal numbers
price = 95.55
pi = 3.14159
print("Price:",price,"Type:",type(price))
print("Pi:", pi,"Type:",type(pi) )

# String (str) - text
greeting = "Hello, World!"
single_char = 'Aasad'
multi_line = """This is a 
multi line
string. Now i 
write this string"""

print("Greeting:",greeting,"Type:",type(greeting))
print("Single Char:",single_char,"Type:",type(single_char))
print("Multi line:",multi_line)

# ami jodi " print korte chai tahole.....
abcd ="\""
print(abcd)

# Boolean (bool) -True or False
is_raining = True
is_sunny = False
print("Is raining:",is_raining,"Type:",type(is_raining))
print("Is sunny:",is_sunny,"Type:",type(is_sunny))

# Boolean from comparisons
result = 5 > 3
print("5 > 3 is:", result, "Type:",type(result))


# Dynamic typing example
my_variable = 42
print("Value:",my_variable,"Type:",type(my_variable))

my_variable = 3.1
print("value:",my_variable,"Type:",type(my_variable))

my_variable = True
print("Value:",my_variable,"Type:",type(my_variable))

# Type conversion (casting)
number_as_string = "123"
actual_number = int(number_as_string)
print("original:",number_as_string,"Type:", type(number_as_string))
print("Converted:",actual_number,"Type:",type(actual_number))

# More example
float_to_int = int(3.8)      # 3 (truncates decimal)
int_to_float = float(5)      # 5.0
number_to_string = str(42)   # "42"

print(f"float_to_int: {float_to_int}")
print(f"int_to_float: {int_to_float}")
print(f"number_to_string: '{number_to_string}'")

# Operators
c = 5/2
print(c)

abd = 7*(5/2)
print(abd)

l = 2+2
print(l)

lo = 7 != 6
print(lo)

k = l % 4
print(k)

# % ber korar upay
u = (500/1000)*100
print(u)

s = 23 // 5
print(s)

# Comparison operators examples
a = 10
b = 20

print(f"a = {a}, b = {b}")
print(f"a == b: {a == b}")  # Equal to
print(f"a != b: {a != b}")  # Not equal to")
print(f"a > b: {a > b}")  # Greater than
print(f"a < b: {a < b}")  # Less than
print(f"a >= b: {a >= b}")  # Greater than or equal 
print(f"a <= b: {a <= b}")  # less than or equal

# comparing different data types
name1 = "Alice"
name2 = "Bob"
age1 = 25
age2 = 25

print(f"'{name1}' == '{name2}': {name1 == name2}")
print(f"'{name1}' < '{name2}':{name1 < name2}")  # Alpabetical order
print(f"{age1} == {age2} : {age1 == age1}")

# Be careful with types!
print(f"5 == '5': {5 == '5'}")     # False - different types
print(f"5 == int('5'): {5 == int('5')}")  # True - same type after conversion


# Logical operators examples
print("=== AND operator ===")
print(f"True and True: {True and True}")
print(f"True and False: {True and False}")
print(f"False and False: {False and False}")

print("\n=== OR operator ===")
print(f"True or True: {(True or True) and False}")
print(f"True or False: {True or False}")
print(f"False or False: {False or False}")

print("\n=== NOT operator ===")
print(f"not True: {not True}")
print(f"not False: {not False}")

# Real-world examples with logical operators
age = 22
has_license = True
has_car = True

# Can drive? (age >= 18 AND has lincense)
can_drive = age >= 18 and has_license
print(f"Can drive: {can_drive}")

# Can go on road trip? (can drive AND has car)
can_road_trip = can_drive and has_car
print(f"Can go on trip: {can_road_trip}")

# Needs transportation? (NOT has car)
needs_transportation = not has_car
print(f"Needs transportatin: {needs_transportation}")


# IF statements
"""if condition:
    # code to execute if condition is True
elif another_condition:
    # code to execute if another_condition is True
else:
    # code to execute if no conditions are True"""


# Simple if statement
temperature = 25

if temperature > 20:
    print("It's warm outside!")
    print("Perfect weather for a walk.")
    print("tai hobe")
print("This line always executes.")

# if-else statement
age = 17

if age >= 18:
    print("You are an adult.")
    print("You can vote!")
else:
    print("You are a minor.")
    years_left = 18 - age
    print(f"You can vote in {years_left} year(s).")

# if-elif_else statement
score = 85

if score >= 90:
    grade = "A"
    message = "Excellent!"
elif score >= 80:
    grade = "B"
    message = "Good job!"
elif score >= 70:
    grade = "C"
    message = "Fair."
elif score >= 60:
    grade = "D"
    message = "Needs improvement."        
else: 
    grade = "F"
    message = "Please study harder"   

print(f"Score: {score}")
print(f"Grade: {grade}")    
print(f"Message: {message}")


# Complex conditions with logical operators
weather = "rainy"
temperature = 15
has_umbrella = False

# Multiple conditions
if weather == "sunny" and temperature > 20:
    print("Perfect day for outdoor activities!")
elif weather == "rainy" and has_umbrella:
    print("You can still go out with your umbrella.")
elif weather == "rainy" and not has_umbrella:
    print("Better stay indoors or get an umbrella.")
else:
    print("Check the weather and dress appropriately.")


    # Nested conditions
a=21;
b=31;
c=40;
if a>20:
  if b<30:
    print("here");
  elif b>30:
    print("here2")


    """ 🏋️ Practice Problems
Let's practice what we've learned with some hands-on problems!

keyboard_arrow_down
Problem 1: Age Classifier
Write a program that classifies a person's life stage based on their age:

0-12: Child
13-19: Teenager
20-59: Adult
60+: Senior"""
# Problem1 soluation
age = 25 # Try changing this value!

if age >= 0 and age <= 12:
    Life_stage = "Child"
elif age >= 13 and age <= 19:
    Life_stage = "Teenager"
elif age >= 20 and age <= 59:
    Life_stage = "Adult"
elif age >= 60:
    Life_stage = "Senior"
else:
    Life_stage = "Invalid age"


print(f"Age: {age}")
print(f"Life stage: {Life_stage}")   

"""Problem 2: Password Strength Checker
Create a password strength checker that validates:

Length >= 8 characters
Contains both letters and numbers
(For simplicity, we'll just check if it has digits)"""
# Problem 2 Solution
password = "mypass123"  # Try different passwords!
print()
# Check length
is_long_enough = len(password) >= 8

# Check if contains digits
has_digits = any(char.isdigit() for char in password)

# Check if contains letters
has_letters = any(char.isalpha() for char in password)

print(f"Password: '{password}'")
print(f"Length >= 8: {is_long_enough}")
# print(f"Has digits: {has_digits}")
# print(f"Has letters: {has_letters}")

if is_long_enough:
    print("✅ Strong password!")
else:
    print("❌ Weak password. Please improve it.")
    if not is_long_enough:
        print("   - Make it at least 8 characters long")
    if not has_digits:
        print("   - Add some numbers")
    if not has_letters:
        print("   - Add some letters")


""" Problem 3: Simple Calculator
Create a simple calculator that performs basic operations based on user input. """       

# Problem 3 Solution
num1 = 10
num2 = 5
operation = "-"  # Try: +, -, *, /

print(f"Number 1: {num1}")
print(f"Number 2: {num2}")
print(f"Operation: {operation}")

if operation == "+":
    result = num1 + num2
    print(f"Result: {num1} + {num2} = {result}")
elif operation == "-":
    result = num1 - num2
    print(f"Result: {num1} - {num2} = {result}")
elif operation == "*":
    result = num1 * num2
    print(f"Result: {num1} * {num2} = {result}")
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"Result: {num1} / {num2} = {result}")
    else:
        print("Error: Cannot divide by zero!")
else:
    print(f"Error: Unknown operation '{operation}'")
    print("Supported operations: +, -, *, /")

""" Problem 4: Number Guessing Game Logic
Create the logic for a number guessing game. """

# Problem 4 Solution
import random

# Generate random number between 1 and 100
secret_number = random.randint(1, 100)
user_guess = 50  # Try different values!
max_attempts = 10
current_attempt = 1

print(f"Welcome to the Number Guessing Game!")
print(f"I'm thinking of a number between 1 and 100.")
print(f"You have {max_attempts} attempts.")
print(f"\nAttempt {current_attempt}: Your guess is {user_guess}")

if user_guess == secret_number:
    print(f"🎉 Congratulations! You guessed it right!")
    print(f"The number was {secret_number}")
elif user_guess < secret_number:
    print(f"📈 Too low! Try a higher number.")
    remaining = max_attempts - current_attempt
    print(f"You have {remaining} attempts left.")
else:  # user_guess > secret_number
    print(f"📉 Too high! Try a lower number.")
    remaining = max_attempts - current_attempt
    print(f"You have {remaining} attempts left.")

# For learning purposes, let's reveal the secret number
print(f"\n(Secret: The number was {secret_number})")


""" Problem 5: Grade Calculator with Statistics
Create a program that calculates the final grade and provides statistics. """

# Problem 5 Solution
# Student scores
midterm = 85
final_exam = 92
assignments = 88
participation = 95

# Weights
midterm_weight = 0.3      # 30%
final_weight = 0.4        # 40%
assignments_weight = 0.2  # 20%
participation_weight = 0.1 # 10%

# Calculate weighted average
final_grade = (midterm * midterm_weight +
               final_exam * final_weight +
               assignments * assignments_weight +
               participation * participation_weight)

print("=== Grade Report ===")
print(f"Midterm: {midterm}% (weight: {midterm_weight*100}%)")
print(f"Final Exam: {final_exam}% (weight: {final_weight*100}%)")
print(f"Assignments: {assignments}% (weight: {assignments_weight*100}%)")
print(f"Participation: {participation}% (weight: {participation_weight*100}%)")
print(f"\nFinal Grade: {final_grade:.1f}%")

# Determine letter grade and status
if final_grade >= 90:
    letter_grade = "A"
    status = "Excellent! 🌟"
elif final_grade >= 80:
    letter_grade = "B"
    status = "Good work! 👍"
elif final_grade >= 70:
    letter_grade = "C"
    status = "Satisfactory 👌"
elif final_grade >= 60:
    letter_grade = "D"
    status = "Needs improvement 📚"
else:
    letter_grade = "F"
    status = "Please see instructor 🆘"

print(f"Letter Grade: {letter_grade}")
print(f"Status: {status}")

# Additional statistics
scores = [midterm, final_exam, assignments, participation]
highest_score = max(scores)
lowest_score = min(scores)
average_score = sum(scores) / len(scores)

print(f"\n=== Statistics ===")
print(f"Highest individual score: {highest_score}%")
print(f"Lowest individual score: {lowest_score}%")
print(f"Simple average: {average_score:.1f}%")
print(f"Weighted average: {final_grade:.1f}%")