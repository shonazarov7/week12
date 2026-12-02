count=0
with open("volunteers.txt", "r") as file:
    for line in file:
        name=line.strip()
        count+=1
        print(f"{count}. {name}")
print(f"Volunteers: {count}")