def add_expense(totals, category, amount):
    if category not in totals:
        totals[category]=0
    totals[category]+=amount
totals={}
with open("expenses.csv", "r") as file:
    header=file.readline()
    for line in file:
        text=line.strip()
        if text=="":
            continue
        parts = text.split(",")
        category = parts[0]
        amount = int(parts[1])
        add_expense(totals, category, amount)
print(totals)



