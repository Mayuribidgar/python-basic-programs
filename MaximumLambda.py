# Lambda function to return the maximum of two numbers

MaximumNo = lambda No1,No2: No1 if No1>No2 else No2

def main():
    No1 = int(input("Enter a number: "))
    No2 = int (input("Enter a Number:"))
    Ret = MaximumNo(No1 , No2)
    print("Maximum Number is :",MaximumNo(No1,No2))

if __name__ == "__main__":
    main()