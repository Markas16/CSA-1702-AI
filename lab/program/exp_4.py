
s = input("Enter a sentence: ")

words = s.split()
words.sort(key=str.lower)

print("Sorted sentence:", " ".join(words))
