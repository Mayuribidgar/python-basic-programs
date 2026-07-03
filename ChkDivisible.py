def ChkDivisible(no):
    if no % 3 == 0 and no % 5 == 0:
        print(no, "is divisible by 3 and 5")
    else:
        print(no, "is not divisible by 3 and 5")

def main():
    value = int(input("Enter a number: "))
    ChkDivisible(value)

if __name__ == "__main__":
    main()