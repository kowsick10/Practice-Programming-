N = [1,2,3,4,5,7,8]
k = []
l = []
for i in N:
    if i % 2 == 0:
        k.append(i)
    else:
        l.append(i)
print(k + l)

