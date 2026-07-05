# Lambda function to return the square of a number

Square = lambda x: x * x

def main():
    Value = int(input("Enter a number: "))
    Ret = Square( Value)
    print("Square is:", Ret)

if __name__ == "__main__":
    main()