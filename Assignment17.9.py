def CountDigits(No):
    Count = 0

    while No > 0:
        Count = Count + 1
        No = No 

    return Count

Value = int(input("Enter number : "))

Result = CountDigits(Value)

print("Number of digits :", Result)