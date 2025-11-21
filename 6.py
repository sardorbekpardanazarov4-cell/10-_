def to_scottish_screaming(text):
    vowels = "aeiouAEIOU"
    result = ""

    for ch in text:
        if ch in vowels:
            result += "E"
        else:
            result += ch.upper()

    return result
