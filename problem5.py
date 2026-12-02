def read_product(line):
    line=line.strip()
    parts=line.split(",")
    name=parts[0]
    price=int(parts[1])
    kg=int(parts[-1])
    return [name, price, kg]
total=0
with open("products.csv", "r") as file:
    header=file.readline()
    for line in file:
        name, price, kg=read_product(line)
        value=(price*kg)
        print(f"{name}: {kg} kg x {price} coins = {value} coins")
        total=value+total
print(f"Total: {total}")
        