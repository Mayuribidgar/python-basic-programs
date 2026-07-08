def SumDigits(No):
    Sum = 0

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No 

    return Sum
def main():
    Value = int(input("Enter number : "))

    Result = SumDigits(Value)

    print("Addition of digits is :", Result)

if __name__ == "__main__":
    main()