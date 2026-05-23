sentence = input()
words = sentence.split()
chars_to_remove = ".,!?:;-()\/'"

no_chars_sentence = [word.strip(chars_to_remove) for word in words]

unique_words = []
for word in no_chars_sentence:
    if word.lower() not in [unique.lower() for unique in unique_words]:
        unique_words.append(word)

print(unique_words)