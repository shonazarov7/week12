def rental_price(price, days):
    total=price*days
    if days>=5:
        total=total-(total*0.10)
    return total
count=0
income=0
with open("cars.csv", "r") as source:
    with open("rentals.csv", "w") as result:
        header=source.readline()
        result.write("car,days,total\n")
        for line in source:
            parts=line.strip().split(",")
            car=parts[0]
            price=int(parts[1])
            days=int(parts[-1])
            total=rental_price(price, days)
            result.write(f"{car}, {days}, {total}\n")
            count+=1
            income=total+income
print(f"Saved {count} rentals to rentals.csv")
print(f"Total income: {income} coins")



