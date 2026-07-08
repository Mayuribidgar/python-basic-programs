
#  7.accepts one number and returns True if number is even otherwise False

def Divisible (No):
   if(No%5==0):
      print("True")
   else: 
      print("False")
    
def main():                           
   No=int(input("Enter Number:"))

   Ret = Divisible(No)  
        
if __name__ =="__main__":
   main()   