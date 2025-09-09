arr = [2, 1, 3, 4]
new_arr = [arr[0]]

for i in range(1, len(arr)):
    new_arr.append(arr[i] + max(new_arr))

print(new_arr)
print("Largest element:", new_arr[-1])  