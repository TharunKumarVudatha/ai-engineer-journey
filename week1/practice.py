def total_for(data, cat_type):
    total = 0
    for d in data:
        if d["category"] == cat_type:
            total =  total + d["amount"]
    return total

data = [
    {"amount": 20, "category": "food"},
    {"amount": 90, "category": "bills"},
    {"amount": 45, "category": "food"},
]
print(total_for(data, "food"))     # 65
print(total_for(data, "bills"))    # 90
print(total_for(data, "travel"))   # 0