numbers = [42, 7, 19, 88, 3, 56, 21]
print("My numbers:", numbers)

biggest = numbers[0]
for n in numbers:
    if n > biggest:
        biggest = n

print("Biggest:", biggest)

smallest = numbers[0]
for n in numbers:
    if n < smallest:
        smallest = n

print("Smallest:", smallest)

total = 0
count = 0

for n in numbers:
    total = total+n
    count = count+1

average = total/count

print("Total:", total)
print("Count:", count)
print(f"Average: {average: .2f}")

print()
print("Checking with Python's built-ins...")
print("max() says:", max(numbers), "| match:", max(numbers) == biggest)
print("min() says:", min(numbers), "| match:", min(numbers) == smallest)
print("sum()/len() says:", sum(numbers)/len(numbers), "|match:", sum(numbers) / len(numbers) == average)


# for n in numbers:
#     if n > numbers: 
#         biggest = n
#     elif n < numbers:
#         smallest = n
#     total = total+n
#     count = count+1