def reverse_words(text):
    words = text.strip().split()     # ortiqcha bo‘sh joylarni olib tashlaydi
    words.reverse()
    return " ".join(words)
