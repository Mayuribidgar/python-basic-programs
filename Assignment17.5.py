def ChkPrime(No):
    Count = 0

    for i in range(1, No + 1):
        if(No % i == 0):
            Count = Count + 1

    if(Count == 2):
        return True
    else:
        return False

Value = int(input("Enter number : "))

Result = ChkPrime(Value)

if(Result == True):
    print("It is Prime Number")
else:
    print("It is not Prime Number")