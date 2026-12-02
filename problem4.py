with open("celsius.txt", "r") as source:
    with open("fahrenheit.txt", "w") as result:
        for line in source:
            celsius=line.strip()
            celsius=int(celsius)
            fah=str((celsius*9/5)+32)
            result.write(f"{celsius} C = {fah} F\n")
