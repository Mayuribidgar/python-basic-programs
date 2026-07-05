words = ["apple", "banana", "cherry", "kiwi", "watermelon", "fig"]
long_words = list(filter(lambda s: len(s) > 5, words))
print(long_words)
