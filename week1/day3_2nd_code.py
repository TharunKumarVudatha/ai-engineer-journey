text = "I love AI and I love Python and AI loves data and AI"

words = text.split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0)+1

repeated = [word for word, number in counts.items() if number>1 ]
print(repeated)