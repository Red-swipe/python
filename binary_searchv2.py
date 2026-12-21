#Binary Search — Final Practice
#Write a complete Python program that:
#numbers = [4, 9, 15, 22, 28, 34, 41, 56, 67, 73, 89]target = int(input("Enter number to search: "))


#Requirements:
#1. Implement Binary Search using while.
#2. Use first, last, mid, and found.
#3. Print the index if found.
#4. Print "Not found" otherwise.
#5. Do not use built-in searching functions.

numbers = [4, 9, 15, 22, 28, 34, 41, 56, 67, 73, 89]



print("Binary search program")
print("---------------------")


search_value = int(input("Enter value to binary search: "))

first = 0 
last = len(numbers) - 1

found = False

while first <= last and found == False:

    mid = (first + last)//2

    if numbers[mid] == search_value:
        found = True
    elif numbers[mid] > search_value:
        last = mid - 1
    elif numbers[mid] < search_value:
        first = mid + 1


if found == True:
    print(f"Value found at position {mid}")
else:
    print("Not found")