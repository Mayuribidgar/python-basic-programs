
def ChkPrime(no):
    if no <= 1:
        print("Not a Prime Number")
        return

    for i in range(2, no):
        if no % i == 0:
            print("Not a Prime Number")
            return

    print("Prime Number")

def main():
    value = int(input("Enter a number: "))
    ChkPrime(value)

if __name__ == "__main__":
    main()