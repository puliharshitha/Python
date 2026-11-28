'''==============================================================
 PYTHON ASSIGNMENT 2: Loops, if-else, Lists and Strings
==============================================================
Level: Beginner
Instructions:
 - Write a separate Python program for each question.
 - Use loops (for / while), if-else, lists and strings.
 - You may use basic built-ins like len(), sum(), max(), min(),
   and methods like append(), split(), upper(), lower().
 - Sample runs are given to show the expected behaviour.
--------------------------------------------------------------


Q1. Class Marks Report
--------------------------------------------------------------
A teacher has the marks of 8 students stored in a list:
  marks = [78, 45, 92, 33, 67, 88, 51, 29]

Write a program to print:
  - The highest and lowest marks
  - The class average
  - How many students passed (pass mark is 35)


marks = [78, 45, 92, 33, 67, 88, 51, 29]

highest = max(marks)
lowest = min(marks)

total = 0
passed = 0

for mark in marks:
    total = total + mark

    if mark >= 35:
        passed = passed + 1

average = total / len(marks)

print("Highest marks:", highest)
print("Lowest marks:", lowest)
print("Class average:", average)
print("Students passed:", passed)



Q2. Grocery Shopping List
--------------------------------------------------------------
Start with an empty shopping list. Keep asking the user to
enter an item name. When the user types "done", stop and
print:
  - The full shopping list, one item per line with a number
  - The total number of items

If the user enters an item that is already in the list, print
"Already added" and do not add it again.

Sample run:
  Enter item: milk
  Enter item: bread
  Enter item: milk
  Already added
  Enter item: done
  1. milk
  2. bread
  Total items: 2


shopping_list = []

while True:
    item = input("Enter item: ")

    if item.lower() == "done":
        break

    if item in shopping_list:
        print("Already added")
    else:
        shopping_list.append(item)

print()

for i in range(len(shopping_list)):
    print(i + 1, ".", shopping_list[i])

print("Total items:", len(shopping_list))



Q3. Username Validator
--------------------------------------------------------------
A website has these rules for usernames:
  - Length must be between 5 and 12 characters
  - It must not contain any spaces
  - It must not start with a digit

Take a username as input and print "Valid username" or the
reason it is invalid.

Sample run:
  Enter username: 7rahul
  Invalid: Username cannot start with a digit


username = input("Enter username: ")

if len(username) < 5 or len(username) > 12:
    print("Invalid: Username must be between 5 and 12 characters")
elif " " in username:
    print("Invalid: Username cannot contain spaces")
elif username[0].isdigit():
    print("Invalid: Username cannot start with a digit")
else:
    print("Valid username")



Q4. Vowel Counter for a Tweet
--------------------------------------------------------------
A social media app wants to analyse a tweet. Take a sentence
as input and count:
  - Number of vowels
  - Number of consonants
  - Number of spaces

(Ignore digits and special characters for vowel/consonant count.)


sentence = input("Enter a sentence: ")

vowels = 0
consonants = 0
spaces = 0

for character in sentence:
    if character.lower() in "aeiou":
        vowels = vowels + 1
    elif character.isalpha():
        consonants = consonants + 1
    elif character == " ":
        spaces = spaces + 1

print("Number of vowels:", vowels)
print("Number of consonants:", consonants)
print("Number of spaces:", spaces)



Q5. Palindrome Name Checker
--------------------------------------------------------------
A game gives bonus points if the player's name reads the same
forwards and backwards (like "Anna" or "Madam").
Take a name as input and check if it is a palindrome.
The check should NOT depend on uppercase/lowercase.

Sample run:
  Enter your name: Anna
  Bonus! Your name is a palindrome.


name = input("Enter your name: ")

name = name.lower()

reverse_name = ""

for character in name:
    reverse_name = character + reverse_name

if name == reverse_name:
    print("Bonus! Your name is a palindrome.")
else:
    print("Your name is not a palindrome.")



Q6. Temperature Tracker
--------------------------------------------------------------
Temperatures recorded in Hyderabad for a week are:
  temps = [32, 35, 38, 41, 36, 29, 40]
  days  = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

Write a program to:
  - Print the days on which temperature was above 37 (heat alert)
  - Print the hottest day and its temperature
  - Create a new list with temperatures converted to Fahrenheit
    (F = C * 9/5 + 32) and print it


temps = [32, 35, 38, 41, 36, 29, 40]
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

print("Heat alert days:")

for i in range(len(temps)):
    if temps[i] > 37:
        print(days[i], "-", temps[i], "C")

hottest = max(temps)
hottest_index = temps.index(hottest)

print("Hottest day:", days[hottest_index])
print("Hottest temperature:", hottest, "C")

fahrenheit = []

for temp in temps:
    f = temp * 9 / 5 + 32
    fahrenheit.append(f)

print("Temperatures in Fahrenheit:", fahrenheit)



Q7. Word Frequency in a Sentence
--------------------------------------------------------------
Take a sentence from the user. Split it into words and print
the longest word and the shortest word. Also print how many
words start with a capital letter.

Sample run:
  Enter a sentence: I love learning Python in Hyderabad
  Longest word: Hyderabad
  Shortest word: I
  Words starting with capital letter: 3


sentence = input("Enter a sentence: ")

words = sentence.split()

longest = words[0]
shortest = words[0]
capital_words = 0

for word in words:

    if len(word) > len(longest):
        longest = word

    if len(word) < len(shortest):
        shortest = word

    if word[0].isupper():
        capital_words = capital_words + 1

print("Longest word:", longest)
print("Shortest word:", shortest)
print("Words starting with capital letter:", capital_words)



Q8. Remove Negative Balances
--------------------------------------------------------------
A bank has a list of account balances:
  balances = [1500, -200, 3000, -50, 0, 750, -1000]

Create two new lists using a loop:
  - positive_accounts : balances greater than 0
  - negative_accounts : balances less than 0

Print both lists and the total amount owed by negative accounts.


balances = [1500, -200, 3000, -50, 0, 750, -1000]

positive_accounts = []
negative_accounts = []

for balance in balances:

    if balance > 0:
        positive_accounts.append(balance)

    elif balance < 0:
        negative_accounts.append(balance)

total_owed = 0

for balance in negative_accounts:
    total_owed = total_owed + balance

print("Positive accounts:", positive_accounts)
print("Negative accounts:", negative_accounts)
print("Total amount owed:", abs(total_owed))



Q9. Password Strength Checker
--------------------------------------------------------------
Take a password as input. Loop through each character and
check whether it has:
  - At least one uppercase letter
  - At least one lowercase letter
  - At least one digit
  - At least 8 characters

Print "Strong" if all conditions are met, "Medium" if 2 or 3
are met, and "Weak" otherwise.

Hint: use isupper(), islower(), isdigit()


password = input("Enter password: ")

has_upper = False
has_lower = False
has_digit = False
has_length = False

for character in password:

    if character.isupper():
        has_upper = True

    if character.islower():
        has_lower = True

    if character.isdigit():
        has_digit = True

if len(password) >= 8:
    has_length = True

conditions = 0

if has_upper:
    conditions = conditions + 1

if has_lower:
    conditions = conditions + 1

if has_digit:
    conditions = conditions + 1

if has_length:
    conditions = conditions + 1

if conditions == 4:
    print("Strong")
elif conditions == 2 or conditions == 3:
    print("Medium")
else:
    print("Weak")



Q10. Simple Name Initials Generator
--------------------------------------------------------------
An office ID card system needs initials. Take a full name
(e.g., "ruchik kumar sharma") and print:
  - The initials in uppercase with dots  -> R.K.S.
  - The name in title case               -> Ruchik Kumar Sharma
  - The name with only the surname in full -> R. K. Sharma


full_name = input("Enter your full name: ")

names = full_name.split()

initials = ""

for name in names:
    initials = initials + name[0].upper() + "."

print("Initials:", initials)

print("Title case:", full_name.title())

surname = names[-1]

short_name = ""

for i in range(len(names) - 1):
    short_name = short_name + names[i][0].upper() + ". "

short_name = short_name + surname.title()

print("Surname format:", short_name)


==============================================================
                       END OF ASSIGNMENT 2
=============================================================='''