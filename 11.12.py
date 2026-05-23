hole_letters = "abdegopq"

def count_holes(text: str):
    holes = 0
    no_holes = 0
    for char in text:
        if char == ' ':
            continue
        if char in hole_letters:
            holes += 1
        else:
            no_holes += 1

    return holes, no_holes

def words_with_two_plus_holes(text: str):
    result = []
    for word in text.split():
        count = sum(1 for char in word if char in hole_letters)
        if count >= 2:
            result.append(word)

    return result

txt = input().strip()

print(count_holes(txt))
print(words_with_two_plus_holes(txt))