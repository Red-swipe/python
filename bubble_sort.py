#Given the array:
#numbers = [29, 10, 14, 37, 13]


#Write a Python program that:
#1. Sorts the array in ascending order using Bubble Sort.
#2. Uses nested loops.
#3. Does not use sort() or sorted().
#4. Prints the sorted array.

numbers = [29,10,14,37,13]


# Outer loop controls the number of passes through the array
# inner loop compares adjacent elements and swaps them if theyre in the wrong order

for x in range(len(numbers) - 1):
    for y in range(len(numbers)-1):
        if numbers[y] > numbers[y+1]:
            temp = numbers[y]
            numbers[y] = numbers[y+1]
            numbers[y+1] = temp


print(numbers)