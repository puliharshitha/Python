'''==============================================================

 PYTHON ASSIGNMENT 3: Loops, if-else, Sets, Tuples, Dictionaries

==============================================================

Level: Beginner

Instructions:

- Write a separate Python program for each question.

- Use loops (for / while), if-else, sets, tuples and

   dictionaries.

- You may use methods like add(), keys(), values(), items(),

   get(), and set operations like union / intersection.

- Sample runs are given to show the expected behaviour.

--------------------------------------------------------------





Q1. Phone Contact Book

--------------------------------------------------------------

Create a dictionary to store contacts (name -> phone number).

Show a small menu in a while loop:

1. Add contact

2. Search contact

3. Show all contacts

4. Exit



- While adding, if the name already exists, print

    "Contact already exists".

- While searching, if the name is not found, print

    "Contact not found".





contacts = {}



while True:

    print("\n1. Add contact")

    print("2. Search contact")

    print("3. Show all contacts")

    print("4. Exit")



    choice = input("Enter choice (1-4): ")



    if choice == "1":

        name = input("Enter name: ").strip()

        if name in contacts:

            print("Contact already exists")

        else:

            phone = input("Enter phone number: ").strip()

            contacts[name] = phone

            print("Contact added.")



    elif choice == "2":

        name = input("Enter name to search: ").strip()

        if name in contacts:

            print(name, "->", contacts[name])

        else:

            print("Contact not found")



    elif choice == "3":

        if len(contacts) == 0:

            print("No contacts saved.")

        else:

            for name, phone in contacts.items():

                print(name, "->", phone)



    elif choice == "4":

        print("Exiting contact book.")

        break



    else:

        print("Invalid choice. Try again.")







Q2. Unique Visitors on a Website

--------------------------------------------------------------

A website logged visitor IDs throughout the day (with repeats):

  visits = [101, 205, 101, 330, 205, 412, 101, 330, 509]



Using a set, find and print:

- The number of total visits

- The number of unique visitors

- The unique visitor IDs in sorted order





visits = [101, 205, 101, 330, 205, 412, 101, 330, 509]



unique_visitors = set()



for visitor_id in visits:

    unique_visitors.add(visitor_id)



sorted_visitors = sorted(unique_visitors)



print("Total visits:", len(visits))

print("Unique visitors:", len(unique_visitors))

print("Unique visitor IDs (sorted):", sorted_visitors)







Q3. Student Marks Dictionary

--------------------------------------------------------------

Marks of students are stored in a dictionary:

  marks = {"Aman": 82, "Priya": 91, "Rahul": 45,

           "Sneha": 67, "Kiran": 30}



Write a program to:

- Print each student's name with "Pass" or "Fail"

    (pass mark is 40)

- Find the topper and their marks

- Create a new dictionary with only the students who passed





marks = {

    "Aman": 82,

    "Priya": 91,

    "Rahul": 45,

    "Sneha": 67,

    "Kiran": 30

}



passed_students = {}

topper = ""

highest_marks = -1



for name, score in marks.items():

    if score >= 40:

        print(name, "- Pass")

        passed_students[name] = score

    else:

        print(name, "- Fail")



    if score > highest_marks:

        highest_marks = score

        topper = name



print("Topper:", topper, "with", highest_marks, "marks")

print("Passed students dictionary:", passed_students)







Q4. Common Friends

--------------------------------------------------------------

Two friends have these friend lists on a social app:

  riya_friends  = {"Aman", "Neha", "Karan", "Sita", "Vikram"}

  arjun_friends = {"Neha", "Vikram", "Pooja", "Aman", "Rohan"}



Print:

- Mutual friends of Riya and Arjun

- Friends only Riya has

- All people in either list (without duplicates)

- Friend suggestions for Riya (Arjun's friends she doesn't know)





riya_friends = {"Aman", "Neha", "Karan", "Sita", "Vikram"}

arjun_friends = {"Neha", "Vikram", "Pooja", "Aman", "Rohan"}



mutual_friends = riya_friends.intersection(arjun_friends)

only_riya = riya_friends - arjun_friends

all_people = riya_friends.union(arjun_friends)

suggestions_for_riya = arjun_friends - riya_friends



print("Mutual friends:", mutual_friends)

print("Friends only Riya has:", only_riya)

print("All people in either list:", all_people)

print("Friend suggestions for Riya:", suggestions_for_riya)







Q5. Character Counter

--------------------------------------------------------------

Take a word or sentence as input. Using a dictionary, count how

many times each character (ignoring spaces) appears. Then print

the character that appears the most.



Sample run:

  Enter text: banana

  {'b': 1, 'a': 3, 'n': 2}

  Most frequent character: a (3 times)





text = input("Enter text: ")



char_count = {}



for ch in text:

    if ch != " ":

        char_count[ch] = char_count.get(ch, 0) + 1



most_freq_char = ""

max_count = 0



for ch, count in char_count.items():

    if count > max_count:

        max_count = count

        most_freq_char = ch



print(char_count)

print("Most frequent character:", most_freq_char, "(" + str(max_count) + " times)")







Q6. Restaurant Menu Billing

--------------------------------------------------------------

A restaurant menu is stored as a dictionary:

  menu = {"dosa": 60, "idli": 40, "vada": 30,

          "coffee": 25, "tea": 15}



Keep asking the customer what they want to order until they

type "bill". For each item:

- If it is on the menu, add its price to the total

- If not, print "Item not available"

At the end, print the total bill. If the total is more than

Rs. 200, apply a 10% discount.





menu = {

    "dosa": 60,

    "idli": 40,

    "vada": 30,

    "coffee": 25,

    "tea": 15

}



total = 0



while True:

    item = input("Enter item (or 'bill' to finish): ").strip().lower()



    if item == "bill":

        break



    if item in menu:

        total = total + menu[item]

        print("Added", item, "- Rs.", menu[item])

    else:

        print("Item not available")



print("Subtotal: Rs.", total)



if total > 200:

    discount = total * 0.10

    final_bill = total - discount

    print("10% discount applied: -Rs.", discount)

    print("Total bill: Rs.", final_bill)

else:

    print("Total bill: Rs.", total)







Q7. City Coordinates (Tuples)

--------------------------------------------------------------

Store cities with their coordinates as tuples in a list:

  cities = [("Hyderabad", 17.38, 78.48),

            ("Mumbai", 19.07, 72.87),

            ("Chennai", 13.08, 80.27),

            ("Delhi", 28.61, 77.20)]



Write a program to:

- Print each city with its latitude and longitude by

    unpacking the tuple in the for loop

- Find the city that is farthest north (highest latitude)

- Try to change the latitude of Mumbai inside a tuple and

    write (as a comment) what error you get and why





cities = [

    ("Hyderabad", 17.38, 78.48),

    ("Mumbai", 19.07, 72.87),

    ("Chennai", 13.08, 80.27),

    ("Delhi", 28.61, 77.20)

]



farthest_north_city = ""

highest_lat = -999



for city, lat, lon in cities:

    print(city, "-> Latitude:", lat, ", Longitude:", lon)

    if lat > highest_lat:

        highest_lat = lat

        farthest_north_city = city



print("Farthest north city:", farthest_north_city, "(" + str(highest_lat) + ")")



# Trying to modify a tuple element raises:

# TypeError: 'tuple' object does not support item assignment

# Reason: Tuples are immutable in Python, meaning their elements cannot be changed in place after creation.

# cities[1][1] = 19.5  # Uncommenting this line causes TypeError







Q8. Library Book Tracker

--------------------------------------------------------------

A library stores book availability in a dictionary:

  books = {"Python Basics": 3, "Data Science 101": 0,

           "Machine Learning": 2, "SQL Guide": 1}

(The number is how many copies are available.)



Ask the user for a book name to borrow:

- If the book doesn't exist, print "Book not found"

- If copies are 0, print "Currently unavailable"

- Otherwise, reduce the count by 1 and print

    "Book issued successfully"

Print the updated dictionary at the end.





books = {

    "Python Basics": 3,

    "Data Science 101": 0,

    "Machine Learning": 2,

    "SQL Guide": 1

}



book_name = input("Enter book name to borrow: ").strip()



if book_name not in books:

    print("Book not found")

elif books[book_name] == 0:

    print("Currently unavailable")

else:

    books[book_name] = books[book_name] - 1

    print("Book issued successfully")



print("Updated books:", books)







Q9. Group Employees by Department

--------------------------------------------------------------

Employee data is stored as a list of tuples (name, department):

  employees = [("Ravi", "IT"), ("Anjali", "HR"),

               ("Suresh", "IT"), ("Meena", "Finance"),

               ("Arun", "HR"), ("Divya", "IT")]



Create a dictionary where each department is a key and the

value is a list of employee names in that department.

Then print how many employees each department has.



Expected dictionary:

  {"IT": ["Ravi", "Suresh", "Divya"],

   "HR": ["Anjali", "Arun"],

   "Finance": ["Meena"]}





employees = [

    ("Ravi", "IT"),

    ("Anjali", "HR"),

    ("Suresh", "IT"),

    ("Meena", "Finance"),

    ("Arun", "HR"),

    ("Divya", "IT")

]



dept_employees = {}



for name, dept in employees:

    if dept not in dept_employees:

        dept_employees[dept] = []

    dept_employees[dept].append(name)



print("Grouped employees:", dept_employees)



for dept, members in dept_employees.items():

    print(dept, "has", len(members), "employees")







Q10. Quiz Answer Checker

--------------------------------------------------------------

The correct answers of a 5-question quiz are stored in a tuple:

  answer_key = ("B", "C", "A", "D", "B")



Ask the student to enter their 5 answers one by one. Compare

each with the answer key and:

- Print which question numbers were correct and which wrong

- Store wrong question numbers in a set

- Print the final score out of 5 and a remark:

      5     : Excellent

      3 - 4 : Good

      0 - 2 : Needs improvement





answer_key = ("B", "C", "A", "D", "B")



wrong_questions = set()

score = 0



for i in range(len(answer_key)):

    q_num = i + 1

    ans = input("Enter answer for Question " + str(q_num) + " (A/B/C/D): ").strip().upper()



    if ans == answer_key[i]:

        print("Question", q_num, ": Correct")

        score = score + 1

    else:

        print("Question", q_num, ": Wrong (Correct answer:", answer_key[i] + ")")

        wrong_questions.add(q_num)



print("Wrong question numbers:", wrong_questions)

print("Final score:", score, "/ 5")



if score == 5:

    print("Remark: Excellent")

elif score >= 3:

    print("Remark: Good")

else:

    print("Remark: Needs improvement")





==============================================================

                       END OF ASSIGNMENT 3

=============================================================='''