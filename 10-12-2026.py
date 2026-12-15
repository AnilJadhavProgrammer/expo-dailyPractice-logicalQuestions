'''
Reverse each word in a sentence without changing the word order.
'''

s = input("Enter a sentence: ")

if s.strip() == "":
    print("Please enter a valid sentence")

else:
    words = s.split()
    result = []

    for i in words:
        result.append(i[::-1])

    print("Reversed sentence:", " ".join(result))