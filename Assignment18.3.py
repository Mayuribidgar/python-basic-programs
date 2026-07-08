def Minimum(Data):
    min = Data[0]

    for i in Data:
        if i < min:
            min = i

    return min


def main():
    Size = int(input("Enter number of elements : "))

    Arr = []

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Arr.append(No)

    Result = Minimum(Arr)

    print("Minimum  number is :", Result)


main()