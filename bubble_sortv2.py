numbers = [38, 12, 45, 7, 29, 16, 3]

n = len(numbers)


for x in range(n-1):
    for y in range(n-1-x):
        if numbers[y] > numbers[y+1]:
            temp = numbers[y]
            numbers[y] = numbers[y+1]
            numbers[y+1] = temp

print(numbers)