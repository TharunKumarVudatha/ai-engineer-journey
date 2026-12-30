expenses = [
    {"amount": 20, "category": "food"},
    {"amount": 90, "category": "bills"},
    {"amount": 45, "category": "food"},
    {"amount": 15, "category": "travel"},
]

def get_expenses(expenses):
    list_of_expenses = []
    for e in expenses:
        list_of_expenses.append(e["amount"])
    return list_of_expenses

result = get_expenses(expenses)
print(result)

def only_category(expenses,category):
    list_of_categries = []
    for e in expenses:
        if category == e["category"]:
            list_of_categries.append(e)
    return list_of_categries

categories_result = only_category(expenses,"food")
print(categories_result)

def average_amount(expenses):
    total = 0
    count = 0
    for e in expenses:
        total += e["amount"]
        count += 1
    if count == 0: return None
    return total/count

print(average_amount(expenses))
print(average_amount([]))