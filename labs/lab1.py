#! /usr/bin/env python3

# Did the lab in a Terminal Menu App, some of the question have instructions in them,
# please read them before running the script for better experience, thank you!!


import math

while True:

    print("\n========= PYTHON LAB ONE MENU =========")
    print("1. Q1 - Name Swap")
    print("2. Q2 - n + nn + nnn")
    print("3. Q3 - Heredoc String")
    print("4. Q4 - Sphere Volume")
    print("5. Q5 - Triangle Area")
    print("6. Q6 - Star Pattern")
    print("7. Q7 - Reverse String")
    print("8. Q8 - Skip Numbers")
    print("9. Q9 - Fibonacci")
    print("10. Q10 - Letters & Digits Count")
    print("0. Exit")

    choice = input("Enter your choice: ")

    # ============== Q1 ================
    if choice == "1":
        first_name = input('Enter First Name -> ')
        last_name = input('Enter Last Name -> ')
        print()
        print(last_name + ' ' + first_name)

    # ============== Q2 ================

    elif choice == "2":
        n = input('Enter an Integer: ')
        print()
        print (int(n) + int(n * 2) + int(n * 3))

    # ============== Q3 ================

    elif choice == "3":
        para_str = """
            Welcome to Python!
            You "don't" need to escape these quotes.
            This
            is a ........ multi-line
            heredoc string -------> example

            Have a great day!
        """

        print()
        print(para_str)

    # ============== Q4 ================

    elif choice == "4":

        r = float(input('Enter Radius of a circle in cm: '))

        volume = (4/3) * math.pi * (r**3)
        print()
        print(volume)

    # ============== Q5 ================

    elif choice == "5":

        print()
        # # method 1
        # b = float(input('Enter Base length of Triangle in cm: '))
        # h = float(input('Enter Height length of Triangle in cm: '))
        # area = (1/2) * b * h
        # print(area)

        # method 2
        b, h = map(int, (input('Enter Base and Height lenghts of Triangle in cm separated with a space: ').split()))
        area = (1/2) * b * h
        print(area)

    # ============== Q6 ================

    elif choice == "6":

        n = 5

        print()
        # uppr half of the drwaing from first line to 5th
        for i in range(1, n + 1):
            for j in range(i):
                print("*", end=" ")
            print() # to get down one line, couldn't make \n work

        # lower half of the drwaing from 6th line to end
        for i in range(n - 1, 0, -1):
            for j in range(i):
                print("*", end=" ")
            print()

    # ============== Q7 ================

    elif choice == "7":

        text = input("Enter a string: ")
        print()
        print(text[::-1]) # used it in ruby, good thing it worked here as well

    # ============== Q8 ================

    elif choice == "8":
        
        print()
        for i in range (1,7,1):
            if i!=3 and i!=6:
                print(i)

    # ============== Q9 ================

    elif choice == "9":

        print()
        a, b = 0, 1

        while b <= 50:
            print(b , end=" ")
            a, b = b, a + b

    # ============== Q10 ================

    elif choice == "10":
        # kindly use "hello123 world45" as test example to test digits detection, letters detection, and space detection
        text = input("Enter a string: ")

        letters = 0
        digits = 0

        for ch in text:
            if ch.isalpha():
                letters += 1
            elif ch.isdigit():
                digits += 1

        print()
        print("Letters:", letters)
        print("Digits:", digits)

    # ============== EXIT ==============
    elif choice == "0":
        print()
        print("Exiting... Goodbye!")
        break

    else:
        print()
        print("Invalid choice, try again.")