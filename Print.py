# 8.Accept Number form user and print that number  * on screen

def Print(No):

    for i in range(No):
        print("*")

def main():
    No =int(input("Enter Number:"))
    Ret = Print(No)

if __name__ =="__main__":
   main()