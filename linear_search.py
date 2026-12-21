# You have this array:
#numbers = [14, 7, 23, 9, 31, 18]


#Write a Python program that:
#1. Takes a number from the user.
#2. Searches for it using linear search.
#3. Prints its position if found.
#. Prints "Not found" otherwise.
#Use a loop. Don't use in, .index() or built-in searching functions.

#Write the code from scratch. Let's see what October/November coding practice left behind.

numbers = [14,7,23,9,31,19]

find_number = int(input("Enter Number to search: "))
y = len(numbers)
x = 0
number_found = False


while number_found == False and x >= y: 
    if find_number == numbers[x]:
        number_found = True 
    else:
        x += 1

if number_found == False:
    print("Not found")
else:
    print(f"Number found at position {x}")