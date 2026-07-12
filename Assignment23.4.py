import multiprocessing
import os

def CountEven(No):
    Count = No // 2

    print("Process ID :", os.getpid())
    print("Input Number :", No)
    print("Even Number Count :", Count)
    print("-------------------------")


def main():
    Data = [1000000, 2000000, 3000000, 4000000]

    pobj = multiprocessing.Pool()

    pobj.map(CountEven, Data)

    pobj.close()
    pobj.join()


if __name__ == "__main__":
    main()