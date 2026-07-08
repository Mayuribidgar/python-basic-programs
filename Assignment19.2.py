Power = lambda No: 2 ** No

def main():
    Value = int(input("Enter number : "))

    Result = Power(Value)

    print("Output :", Result)

if __name__ == "__main__":
    main()