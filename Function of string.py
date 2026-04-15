string = input("Enter a string:")
length =0
for i in string:
    length +=1
    print("Length of string:" ,length)



    string = input("Enter a string:") 
    if len (string) <2 :
          print ("Empty string")
    else:
         result = string [:2] + string [-2:]
         print ("Result :", result)


         string1 = input ("Enter first string :")
         string2 = input ("Enter second string :")

         result = string1 + string2

         print(" concatenated string :" ,result)

