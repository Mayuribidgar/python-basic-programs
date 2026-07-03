def DisplayOdd(no):
    for i in range(1, no + 1, 2):
        print(i, end=" ")

def main():
    value = int(input("Enter a number: "))
    DisplayOdd(value)

if __name__ == "__main__":
    main()