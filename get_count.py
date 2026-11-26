def get_count(sentence):
    result = 0
    for letter in sentence:
        if letter in "aeiou":
            result = result + 1
    return result
