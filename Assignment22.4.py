import multiprocessing
import time

def SumPower(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + (i ** 5)

    return Sum


def main():
    Data = [1000000, 2000000, 3000000, 4000000]

    StartTime = time.time()

    pobj = multiprocessing.Pool()

    Result = pobj.map(SumPower, Data)

    pobj.close()
    pobj.join()

    EndTime = time.time()

    for i in range(len(Data)):
        print("Sum of powers up to", Data[i], "=", Result[i])

    print("Execution Time :", EndTime - StartTime)


if __name__ == "__main__":
    main()