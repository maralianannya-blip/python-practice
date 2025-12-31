def is_palindrome(s):
    s = s.lower().replace(" ", "")  
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])


def word_frequency(text):
    words = text.lower().split()
    return {word: words.count(word) for word in set(words)}


if __name__ == "__main__":
    phrase = "Never odd or even"
    print(f"Is '{phrase}' a palindrome? ->", is_palindrome(phrase))

    text = "Python is fun and Python is powerful"
    print("Word frequencies:", word_frequency(text))
