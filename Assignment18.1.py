def ListSum(Data):
    Sum = 0

    for i in Data:
        Sum = Sum + i

    return Sum

def main():
    No = int(input("Enter number of elements : "))

    Arr = []

    for i in range(No):
        Arr.append(int(input()))

    print("Addition of all elements is :", ListSum(Arr))

if __name__ == "__main__":
    main()