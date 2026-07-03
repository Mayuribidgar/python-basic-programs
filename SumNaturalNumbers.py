def SumNatural(no):
    sum = 0

    for i in range(1, no + 1):
        sum = sum + i

    print("Sum is:", sum)

def main():
    value = int(input("Enter a number: "))
    SumNatural(value)

if __name__ == "__main__":
    main()