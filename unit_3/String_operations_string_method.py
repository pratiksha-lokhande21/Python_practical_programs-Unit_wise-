s = input("Enter a sentence: ")

print("Length:", len(s))
print("Uppercase:", s.upper())
print("Lowercase:", s.lower())
print("Remove spaces:", s.strip())

word = input("Enter word to replace: ")
new = input("Enter new word: ")
print("Replace:", s.replace(word, new))

ch = input("Enter character: ")
print("Count:", s.count(ch))

sub = input("Enter substring: ")
print("Starts with:", s.startswith(sub))
print("Ends with:", s.endswith(sub))

print("Concatenation:", s + " Python")
print("Repetition:", s * 2)
print("Membership:", "Python" in s)