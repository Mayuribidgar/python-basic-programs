import threading

SumResult = 0
ProductResult = 1

def SumList(Data):
    global SumResult

    for i in Data:
        SumResult = SumResult + i


def ProductList(Data):
    global ProductResult

    for i in Data:
        ProductResult = ProductResult * i


def main():
    Arr = []

    Size = int(input("Enter number of elements : "))

    print("Enter the elements :")

    for i in range(Size):
        No = int(input())
        Arr.append(No)

    T1 = threading.Thread(target=SumList, args=(Arr,))
    T2 = threading.Thread(target=ProductList, args=(Arr,))

    T1.start()
    T2.start()

    T1.join()
    T2.join()

    print("Sum of elements is :", SumResult)
    print("Product of elements is :", ProductResult)


if __name__ == "__main__":
    main()