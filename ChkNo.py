#  Accept Number form user and Check Positive Negative and Zero.
def ChkNo(No):
   if(No>0):
      print("Positive Number:")
   elif(No<0):
      print("Negative Number:")
   
   else:
      print("Number is Zero:")
      
def main(): 
  No= int (input("Enter Number"))
  ChkNo(No)


if __name__ =="__main__":
   main()