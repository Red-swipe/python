# **Practice Question: Modular Searching & Sorting**
#
# Write a Python program containing these **three procedures**:
#
# 1. `LinearSearch(numbers, target)`
# 2. `BubbleSort(numbers)`
# 3. `BinarySearch(numbers, target)`
#
# **Requirements:**
#
# - Each algorithm must be implemented inside its own procedure.
# - Linear Search and Binary Search should return the index if found, otherwise `-1`.
# - Bubble Sort should sort the array in ascending order.
# - Create a main program that displays a menu:
#
#   - 1. Linear Search
#   - 2. Bubble Sort
#   - 3. Binary Search
# - Ask the user to select an option.
# - Call the corresponding procedure.
# - For Binary Search, make sure the array is sorted before searching.
# - Do not use built-in sorting or searching functions.
#
# **Use this array:**
#
# numbers = [31, 12, 45, 7, 29, 16, 3]
#
# **No Insertion Sort included.**




numbers = [31, 12, 45, 7, 29, 16, 3]
print("[31, 12, 45, 7, 29, 16, 3]")
print("HELLO WORLDD")


def linear_search(numbers,target):

    #global numbers, target

    found = False 
    x = 0 
    run = len(numbers)

    while found == False and x > run:
        if numbers[x] == target:
            found = True
        else:
            x += 1

    if found == True:
        return print(f"Found at node{x}")
    else:
        return -1



def bubble_sort(numbers):
    array_length = len(numbers)


    for x in range(array_length-1):
        for y in range(array_length -x -1):
            if numbers[y] > numbers[y+1]:
                temp = numbers[y]
                numbers[y] = numbers[y+1]
                numbers[y+1] = temp

    return numbers


def binary_search(s_v,numbers):
    first = 0
    last = len(numbers) -1
    found = False

    while first <= numbers and found == False:

        mid = (first+last) //2

        if numbers[mid] == s_v:
            found = True
        elif numbers[mid] > s_v:
            last = mid - 1
        elif numbers[mid] < s_v:
            first = mid + 1


    found_print = str(f"Found at {mid}")

    if found == True:
        return found_print
    else:
        return -1
        
        


print("Enter procedure to follow on following array: ")
print(numbers)
print("" \
"1. Linear Search" \
"2. Bubble Sort" \
"3. Binary search")
procedure_option=int(input("   "))



if procedure_option == 1:
    target = int(input("Enter number to search: "))
    linear_search()
elif procedure_option == 2:
    bubble_sort()
elif procedure_option == 3:
    s_v = int(input("Enter Value to search: "))
    binary_search()