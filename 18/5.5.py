# Program zlicza, ile razy każde słowo występuje w podanym tekście.

paragraph = "cat dog mouse cat rat cat mouse"

words = paragraph.split()

word_counts = {}

for word in words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

for word in word_counts:
    print(f"{word}: {word_counts[word]}")