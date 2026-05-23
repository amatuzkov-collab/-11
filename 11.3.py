sentence = input()
words = sentence.split()
chars_to_remove = ".,!?:;-()\/'"

result = [word.strip(chars_to_remove) for word in words]

print(result)