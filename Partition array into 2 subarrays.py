arr = [5, 0, 3, 8, 6]
for i in range(1, len(arr)):
    if max(arr[:i]) < min(arr[i:]):
        print("Left:", arr[:i])
        print("Right:", arr[i:])
        break
