def Frequency(Data, No):
    return Data.count(No)

def main():
    Size = int(input("Enter number of elements : "))

    Arr = [int(input()) for i in range(Size)]

    Search = int(input("Enter element to search : "))

    print("Frequency is :", Frequency(Arr, Search))

if __name__ == "__main__":
    main()