def DisplayEven(no):
    for i in range(2, no + 1, 2):
        print(i, end=" ")

def main():
    value = int(input("Enter a number: "))
    DisplayEven(value)

if __name__ == "__main__":
    main()