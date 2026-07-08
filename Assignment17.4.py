def AddFactors(NO):
    Sum = 0
    for i in range(1, NO):
       if NO % i == 0:
          Sum = Sum + i
    return Sum


def main():
   
  NO = int(input("Enter a number: "))
  Result = AddFactors(NO)
  print("Addition of factors is :", Result)  
    
if __name__ == "__main__":
    main()