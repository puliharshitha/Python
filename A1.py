'''==============================================================
 PYTHON ASSIGNMENT 1: if-else, for loops, while loops
==============================================================
Level: Beginner
Instructions:
 - Write a separate Python program for each question.
 - Use input() to take values from the user wherever needed.
 - Use only if / elif / else, for loops and while loops.
   (No lists, dictionaries or functions are needed.)
 - Sample runs are given to show the expected behaviour.
   Your output does not need to match word for word.
--------------------------------------------------------------


Q1. Movie Ticket Counter
--------------------------------------------------------------
A cinema charges ticket prices based on age:
  - Below 5 years   : Free
  - 5 to 17 years   : Rs. 100
  - 18 to 59 years  : Rs. 200
  - 60 and above    : Rs. 120

Ask the customer for their age and print the ticket price.

Sample run:
  Enter your age: 65
  Your ticket price is Rs. 120


age = int(input("Enter your age: "))

age = int(input("Enter your age:"))

if age < 5:
    print("Your ticket price is Rs. 0")
elif age <= 17:
    print("Your ticket price is Rs. 100")
elif age <= 59:
    print("Your ticket price is Rs. 200")
else:
    print("Your ticket price is Rs. 120")



Q2. Electricity Bill Calculator
--------------------------------------------------------------
The electricity board charges as follows:
  - First 100 units       : Rs. 3 per unit
  - Next 100 units (101-200): Rs. 5 per unit
  - Above 200 units       : Rs. 8 per unit

Take the number of units consumed and print the total bill.

Sample run:
  Enter units consumed: 250
  Total bill: Rs. 1200
  (100*3 + 100*5 + 50*8 = 300 + 500 + 400)

units = int(input("Enter units consumed:"))

if units <= 100:
    bill = units * 3
elif units <= 200:
    bill = 100 * 3 + (units - 100) * 5
else:
    bill = 100 * 3 + 100 * 5 + (units - 200) * 8

print("Total bill: Rs.", bill)




Q3. Multiplication Table for a Kid
--------------------------------------------------------------
A little kid wants to learn tables. Ask for a number and print
its multiplication table from 1 to 10 using a for loop.

Sample run:
  Enter a number: 7
  7 x 1 = 7
  7 x 2 = 14
  ...
  7 x 10 = 70

number = int(input("Enter a number:"))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


Q4. Savings Piggy Bank
--------------------------------------------------------------
Riya puts money into her piggy bank every day. Her goal is
Rs. 1000. Using a while loop, keep asking how much she saved
today and add it to the total. Stop when the total reaches or
crosses Rs. 1000, then print how many days it took.

Sample run:
  Enter today's savings: 300
  Enter today's savings: 450
  Enter today's savings: 400
  Goal reached in 3 days! Total saved: Rs. 1150


total = 0
days = 0

while total < 1000:
    savings = int(input("Enter today's savings:"))
    total = total + savings
    days = days + 1

print("Goal reached in", days)
print("Total saved: Rs.", total)


Q5. ATM PIN Check
--------------------------------------------------------------
An ATM's correct PIN is 4321. The user gets only 3 attempts.
  - If the PIN is correct, print "Access granted".
  - If wrong, print "Wrong PIN" and ask again.
  - After 3 wrong attempts, print "Card blocked".

Sample run:
  Enter PIN: 1111
  Wrong PIN
  Enter PIN: 4321
  Access granted

correct_pin = 4321
attempts = 0

while attempts < 3:
    pin = int(input("Enter PIN:"))

    if pin == correct_pin:
        print("Access granted")
        break
    else:
        print("Wrong PIN")
        attempts = attempts + 1

if attempts == 3:
    print("Card blocked")


Q6. Even and Odd Counter
--------------------------------------------------------------
A teacher wants to know how many roll numbers from 1 to N are
even and how many are odd. Ask for N and use a for loop to
count them.

Sample run:
  Enter N: 15
  Even numbers: 7
  Odd numbers: 8

n = int(input("Enter N:"))

even = 0
odd = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("Even numbers:", even)
print("Odd numbers:", odd)


Q7. Number Guessing Game
--------------------------------------------------------------
The secret number is 27 (store it in a variable). Keep asking
the player to guess until they get it right. After each wrong
guess, tell them "Too high" or "Too low". At the end, print
how many guesses they took.

Sample run:
  Guess the number: 50
  Too high
  Guess the number: 20
  Too low
  Guess the number: 27
  Correct! You took 3 guesses.

secret_number = 27
guesses = 0

while True:
    guess = int(input("Guess the number:"))
    guesses = guesses + 1

    if guess > secret_number:
        print("Too high")
    elif guess < secret_number:
        print("Too low")
    else:
        print("Correct! You took", guesses, "guesses.")
        break


Q8. Exam Result with Grade
--------------------------------------------------------------
Take marks (out of 100) of a student and print the grade:
  - 90 and above : A
  - 75 to 89     : B
  - 50 to 74     : C
  - 35 to 49     : D
  - Below 35     : Fail
If the marks entered are less than 0 or more than 100, print
"Invalid marks".

marks = int(input("Enter marks:"))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
elif marks >= 35:
    print("Grade: D")
else:
    print("Fail")

Q9. Sum of Digits on a Bill Number
--------------------------------------------------------------
A shop gives a free gift if the sum of the digits of the bill
number is more than 20. Take the bill number (as an integer)
and use a while loop with % and // to find the sum of its
digits. Print whether the customer gets a gift.

Sample run:
  Enter bill number: 98765
  Sum of digits: 35
  Congratulations! You win a free gift.

bill_number = int(input("Enter bill number:"))

sum_digits = 0

while bill_number > 0:
    digit = bill_number % 10
    sum_digits = sum_digits + digit
    bill_number = bill_number // 10

print("Sum of digits:", sum_digits)

if sum_digits > 20:
    print("Congratulations! You win a free gift.")
else:
    print("Sorry! You do not win a free gift")

Q10. Staircase Pattern
--------------------------------------------------------------
A game developer needs a simple staircase made of '*'.
Ask for the number of steps and print the pattern using
nested for loops.

Sample run:
  Enter number of steps: 4
  *
  * *
  * * *
  * * * *

steps = int(input("Enter number of steps:"))

for i in range(1, steps + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
==============================================================
                       END OF ASSIGNMENT 1
=============================================================='''