s1 = "hello"
s2 = "World"

result = ""
for ch in s1:
    if ch not in s2:
        result += ch

print(result)  
