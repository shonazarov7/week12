numbers=[]
with open("visitors.txt", "r") as file:
    for line in file:
        text=line.strip()
        if text=="":
            continue
        a=int(text)
        numbers.append(a)
print(f"Days: {len(numbers)}")
print(f"Total visitors: {sum(numbers)}")
print(f"Average: {(sum(numbers))/(len(numbers))}")
print(f"Busiest day: {max(numbers)}")