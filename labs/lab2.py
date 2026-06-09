#! /usr/bin/env python3

# Did the lab in a Terminal Menu App, some of the question have instructions in them,
# please read them before running the script for better experience, thank you!!

import random

while True:

    print("\n========= PYTHON LAB ONE MENU =========")
    print("1. Q1 - Reduce List")
    print("2. Q2 - Front & Back String")
    print("3. Q3 - Similar Numbers")
    print("4. Q4 - Bubble Sort")
    print("5. Q5 - Guess Game")
    print("0. Exit")

    choice = input("Enter your choice: ")

    # ============== Q1 ================
    
    if choice == "1":

        def remove_adjacent_repeated(lst):

            if not lst:
                return []

            result = [lst[0]]

            for i in range(1, len(lst)):
                if lst[i] != lst[i - 1]:
                    result.append(lst[i])

            return result
        
        nums = [1, 2, 2, 2, 3, 3, 1]

        # if want to try user input
        # nums = list(map(int, input("Enter numbers separated by space: ").split()))

        print()
        print(remove_adjacent_repeated(nums))

    # ============== Q2 ================

    elif choice == "2":
        
        def split_string(s):
            mid = (len(s) + 1) // 2  # ensures front gets extra char if odd as it goes to nearest bigger integer, i suppose, yse it worked
            return s[:mid], s[mid:] # one goes from start to mid the second goes from mid to end


        a = input("Enter string a: ")
        b = input("Enter string b: ")

        a_front, a_back = split_string(a)
        b_front, b_back = split_string(b)

        result = a_front + b_front + a_back + b_back
        print()
        print(result)


    # ============== Q3 ================

    elif choice == "3":

        def similar_numbers(lst):
            
            if not lst:
                print('Please Provide a List of Numbers')
                return False
            
            for i in range(len(lst)):
                for j in range(i + 1, len(lst)):
                    if lst[i] == lst[j]:
                        return False
            return True
        
        print()
        print(similar_numbers([1, 5, 7, 9]))
        print(similar_numbers([2, 4, 5, 5, 7, 9]))

        # # user input test
        # nums_list = list(map(int, input("Enter numbers separated by space: ").split()))
        # print(similar_numbers(nums))

    # ============== Q4 ================
    
    elif choice == "4":

        def bubble_sort(lst):
            n = len(lst)

            for i in range(n):
                for j in range(0, n - i - 1):
                    if lst[j] > lst[j + 1]:
                        lst[j], lst[j + 1] = lst[j + 1], lst[j]

            return lst

        nums = list(map(int, input("Enter numbers separated by space: ").split()))

        print("Sorted list:", bubble_sort(nums))

    # ============== Q5 ================
    
    elif choice == "5":

        def play_game():
            tries = 10
            number = random.randint(1, 100)
            guessed_numbers = set()

            print("\n Welcome to Guess Game, where you guess an number between 1 and 100")

            while tries > 0:
                guess = input(f"\nEnter your guess (You have {tries} tries left): ")

                if not guess.isdigit():
                    print("Please enter a valid number")
                    continue

                guess = int(guess)

                # out of range
                if guess < 1 or guess > 100:
                    print("Not allowed! Number must be between 1 and 100")
                    continue

                # repeated guess
                if guess in guessed_numbers:
                    print("You already tried this number!")
                    continue

                guessed_numbers.add(guess)

                # correct guess
                if guess == number:
                    print("Congratulations! You guessed it!")

                    tries -= 1  # correct guesses still consume a try as required in the qustion

                    # generate new number if tries remain
                    if tries > 0:
                        number = random.randint(1, 100)
                        guessed_numbers.clear()
                        print("New round started! New number generated.")
                    continue

                # wrong guess
                if guess < number:
                    print("GOO HIGHERR!!")
                else:
                    print("GOO LOWERRR!!")

                tries -= 1

            # game over
            print("\n Out of tries!")

            again = input("Do you want to play again? (y/n): ").lower()

            if again == "y":
                play_game()
            else:
                print("Thanks for playing!!!")


        # start game
        play_game()


    # ============== Q6 ================

    # Hacker Rank submission sent in the email as a screenshot and here is the code

    # import math
    # import os
    # import random
    # import re
    # import sys

    #
    # Complete the 'diagonalDifference' function below.
    #
    # The function is expected to return an INTEGER.
    # The function accepts 2D_INTEGER_ARRAY arr as parameter.
    #

        # def diagonalDifference(arr):
            
        #     lenght_of_array = len(arr)
            
        #     sum_left_to_right = 0
        #     sum_right_to_left = 0
            
        #     for i in range(lenght_of_array):
        #         sum_left_to_right += arr[i][i]
        #         sum_right_to_left += arr[i][lenght_of_array - i -1]
                
        #     return abs(sum_left_to_right - sum_right_to_left)

        # if __name__ == '__main__':
        #     fptr = open(os.environ['OUTPUT_PATH'], 'w')

        #     n = int(input().strip())

        #     arr = []

        #     for _ in range(n):
        #         arr.append(list(map(int, input().rstrip().split())))

        #     result = diagonalDifference(arr)

        #     fptr.write(str(result) + '\n')

        #     fptr.close()


    # ============== EXIT ==============
    elif choice == "0":
        
        print()
        print("Exiting... Goodbye!")
        break

    else:
        print()
        print("Invalid choice, try again.")