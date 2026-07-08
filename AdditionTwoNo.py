# 3. Addition Two Numbers
def Add(No1,No2):
   Ans= No1 +No2 
   return Ans
      
def main():
   No1 = int(input("Enter the NUmber : "))
   No2 = int (input("Enter the Number :"))

   Ret=Add(No1,No2)    
   print("Addition is :",Ret)                      
    
if __name__ =="__main__":
   main()
