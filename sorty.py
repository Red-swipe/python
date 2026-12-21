a_list = [31,21,11,39,14,0,-1]

n = len(a_list)

for i in range(1,n):
  insert_index = i
  current_value = a_list[i]
  for j in range(i-1, -1, -1):
     if a_list[j] > current_value:
       a_list[j+1] = a_list[j]
       insert_index = j
     else:
       break
  a_list[insert_index] = current_value

print(a_list)
