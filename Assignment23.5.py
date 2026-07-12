import multiprocessing
import os

def Factorial(No):
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    print("Process ID :", os.getpid())
    print("Input Number :", No)
    print("Factorial :", Fact)
    print("-------------------------")


def main():
    Data = [10, 15, 20, 25]

    pobj = multiprocessing.Pool()

    pobj.map(Factorial, Data)

    pobj.close()
    pobj.join()


if __name__ == "__main__":
    main()