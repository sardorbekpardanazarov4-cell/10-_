def vowels(word):
    v = "aeiou"
    count = 0
    for ch in word.lower():
        if ch in v:
            count += 1
    return count


def consonants(word):
    v = "aeiou"
    count = 0
    for ch in word.lower():
        if ch.isalpha() and ch not in v:
            count += 1
    return count
