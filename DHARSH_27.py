""""text=input("enter a passport name: ")
c=text.title()
print(c)
"""




text = input("Enter a sentence: ")
words = text.split()
capitalized_words = [word[0].upper() + word[1:].lower() for word in words]
output = " ".join(capitalized_words)
print(output)
