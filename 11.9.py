import string

lines = []
while True:
    line = input()
    if line == '':
        break
    lines.append(line)

full_text = ''.join(lines).lower()

for char in string.punctuation:
    full_text = full_text.replace(char, ' ')

words = full_text.split()

word_counts = {}
first_appearance = []

for word in words:
    if word not in word_counts:
        word_counts[word] = 1
        first_appearance.append(word)
    else:
        word_counts[word] += 1

first_appearance.sort(key=lambda w: word_counts[w], reverse=True)

for word in first_appearance:
    print(word)