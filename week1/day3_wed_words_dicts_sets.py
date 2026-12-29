text = "the cat sat on the mat and the dog sat on the dog"
print("=== PART 1: Word counter ===")
words = text.split()
print("Words:", words)

counts = {}

for word in words:
    if word in counts:
        counts[word] = counts[word] + 1
    else:
        counts[word] = 1

print("Counts:", counts)

for word, number in counts.items():
    print(f" '{word}' appears {number} time(s)")

counts2 = {}
for word in words:
    counts2[word] = counts2.get(word, 0) + 1
print("Same counts using .get():", counts2 == counts )

print()
print("=== PART 2: Remove duplicates with a set ===")

unique_words = set(words)
print("Unique words(set):", unique_words)
print("Number of words:", len(words))
print("Number of UNIQUE words:", len(unique_words))

print("Sorted unique words:", sorted(unique_words))

print("Is 'cat' in the text?", "cat" in unique_words)
print("Is 'bird' in the text?", "bird" in unique_words)

print()
print("=== PART 3: List comprehensions ===")
nums = [1,2,3,4,5,6,7,8,9,10]

squares_loop = []
for n in nums:
    squares_loop.append(n*n)

squares = [n*n for n in nums]
print("1. Squares:", squares, "| same as loop:", squares == squares_loop)

evens = [n for n in nums if n%2 ==0]
print("2. Evens:", evens)

shout = [w.upper() for w in ["hello", "ai", "engineer"]]
print("3. Uppercase:", shout)

lengths = [len(w) for w in words]
print("4. word lengths:", lengths)

long_words = [w.upper() for w in words if len(w) > 2]
print("5. Long words, uppercased:", long_words)

squares_lookup = {n: n*n for n in [1,2,3]}
print("Bonus dict comprehension:", squares_lookup)