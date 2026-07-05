# Lambda function to return the Cube of a number

Cube = lambda x: x * x *x

def main():
    Value = int(input("Enter a number: "))
    Ret = Cube( Value)
    print("Cube is:", Ret)

if __name__ == "__main__":
    main()