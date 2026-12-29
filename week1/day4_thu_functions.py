def calculate_tip(bill, tip_percent=15, people=1):
    """Return (tip, total, per_person) for a bill.
    
    tip_percent=15 is a DEFAULT: if you don't pass it, 15 is used.
    """

    tip = bill*(tip_percent/100)
    total = bill + tip
    per_person = total / people
    return tip, total, per_person

def find_biggest(numbers):
    """Return the largest number in a list (no max())."""
    biggest = numbers[0]
    for n in numbers:
        if n > biggest:
            biggest = n
    return biggest

def find_smallest(numbers):
    """Return the average of a list (no sum() or len())."""
    smallest = numbers[0]
    for n in numbers:
        if n < smallest:
            smallest = n
    return smallest

def find_average(numbers):
    """Return the average of a list (no sum() or len())."""
    total = 0
    count = 0
    for n in numbers:
        total += n
        count += 1
    return total/count

def list_stats(numbers):
    """Use the three functions above and return all athe results in a dict.
    This is a function calling other functions. Small pieces -> biggers tools.
    """

    return {
        "biggest": find_biggest(numbers),
        "smallest": find_smallest(numbers),
        "average": find_average(numbers),
    }

def count_words(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) +1
    return counts

def unique_words(text):
    return sorted(set(text.lower().split()))

def most_common_word(text):
    counts = count_words(text)
    best_word = None
    best_count = 0
    for word, count in counts.items():
        if count > best_count:
            best_word =  word
            best_count  = count
    return best_word, best_count

if __name__ == "__main__":
    print("=== Tip ===")
    tip, total, each = calculate_tip(100,20,4)
    print(f"Bill 100, 20% tip, 4 people -> tip {tip:.2f}, total {total:.2f}, each {each:.2f}")

    tip, total, each = calculate_tip(50)
    print(f"Bill 50 with defaults -> tip {tip:.2f}, total {total:.2f}")

    print()
    print("=== List stats ===")
    print(list_stats([42,7,19,88,56,21]))
    print(list_stats([5,5,5]))

    print()
    print("===Words")
    #sentence = "The cat sat on the mat and the dog sat on the log"
    sentence = None
    print("Counts:", count_words(sentence))
    print("Unique:", unique_words(sentence))
    print("Most common:", most_common_word(sentence))