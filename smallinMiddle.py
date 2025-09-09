from os import Remove
arr = [7,3,9,2,5]
smallest = min (arr)
arr Remove(smallest)
mid = len(arr) // 2
arr.insert(mid, smallest)
print("Result" + arr)