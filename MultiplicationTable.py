def DisplayTable(no):
    for i in range(1, 11):
        print(no * i, end=" ")

def main():
    value = int(input("Enter a number: "))
    DisplayTable(value)

if __name__ == "__main__":
    main()