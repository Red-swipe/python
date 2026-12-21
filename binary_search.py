numbers = [3, 7, 12, 16, 29, 38, 45, 51, 63]

first = 0
last = 8
target = 63
found = False


while first <= last and found == False:

    mid = (first+last)//2

    if numbers[mid] == target:
        found = True 
    elif numbers[mid] < target:
        first = mid + 1
        # search towards the right        
    elif numbers[mid] > target:
        last = mid -1 
        #search towards the left: 

if found == True:
    print(f"Value found at position {mid}")
else:
    print("Not found")


