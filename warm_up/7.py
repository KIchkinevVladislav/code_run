import sys

words = set()

for line in sys.stdin:
    cleaned_line = line.strip()
    words_list = cleaned_line.split()

    for word in words_list:

        if word not in words:
            words.add(word)
        else:
            continue

print(len(words))
