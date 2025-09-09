def find_vowels(s):
    vowels = "aeiouAEIOU"
    result = [ch for ch in s if ch in vowels]
    return result

test = "Hello World"
print("Vowels:", find_vowels(test))
