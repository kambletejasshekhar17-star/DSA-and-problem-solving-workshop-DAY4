# print('prasahantjha777'.isalnum())
# print('prashantjha'.isalpha())
# print('777f'.isdigit())
# print('sdsdsdsd'.islower())
# print(''.islower())
# print('PRASHANTj'.isupper())
# print('My Name Is Prashant '.istitle())
# print(''.istitle())
# print(''.isspace())
# print("Hello".startswith("He"))
# print("Hello".endswith("lo"))

# =======================================================================================

# print("Prashant".find("z"))
# print("Prashant".index("r"))
# print("Prashant jha".count("a"))


#=========================================================================


#check if a key  exits in dectionary
# q=write a function to check if a key exits ina dictonary.("name", "Alice","age":30).

# data = {"name": "Alice", "age": 30}

# key = "age"

# if data.get(key) is not None:
#     print("Key exists")
# else:
#     print("Key does not exist")

#==============================================================================


# write a function to count the frequency of element in a list using a dict.
#(1,2,2,3,4,3,5)

# my_list = [1,2,2,3,4,3,5]
# frequency_dict = {}
# for item in my_list:
#     if item in frequency_dict:
#         frequency_dict[item] += 1
#     else:
#         frequency_dict[item] = 1
# print(frequency_dict)


#=======================================================================#


# n1 = int(input("Enter first value:"))
# n2 = int(input("Enter second value:"))
# try :
#     print(n1/n2)
# except:
#     print("can't devide by zero")
# print("to be continue")


#========================================================================

# try :
#     n1 = int(input("Enter first value:"))
#     n2 = int(input("Enter second value:"))
#     print(n1/n2)
# except ZeroDivisionError:
#      print("can't devide by zero")
# except ValueError:
#      print("Enter only integer")

#      print("to be continue")

     
#==================================================================

# try:
#     a=int(input("enter first integer no"))
#     b=int(input("enter second integer no"))
#     print(a/b)
# except (ValueError,ZeroDivisionError) as message :
#     print(message)


#=======================================================================

# try:
#     a=int(input("enter first integer no"))
#     b=int(input("enter second integer no"))
#     print(a/b)
# except (ValueError,ZeroDivisionError) as message :
#     print("enter correct number:",message)
# except:
#     print ("this is default number",message)

    #============================================================================


# try:
#     a=int(input("enter first integer no :"))
#     b=int(input("enter second integer no:"))
#     print(a/b)
# except (ValueError,ZeroDivisionError) as message :
#     print("enter correct number:",message)
# else:
#     print("everything is ok")


#====================================================================================


# try:
#     a=int(input("enter first integer no :"))
#     b=int(input("enter second integer no:"))
#     print(a/b)
# except (ValueError,ZeroDivisionError) as message :
#     print("enter correct number:",message)
# finally:
#     print("I WILL ALLWAYS EXECUTED")


#=======================================================================================

# try:
#     a=int(input("enter first integer no :"))
#     b=int(input("enter second integer no:"))
#     try:
#          print(a/b)
#     except ZeroDivisionError as message :
#         print(message)
# except ValueError as message:
#     print(message)


#===============================================================================================


# try:
#     a=int(input("enter first integer no :"))
#     b=int(input("enter second integer no:"))
#     print(a/b)
# except (ValueError,ZeroDivisionError) as message :
#     print(message)
# else:
#     print("there is no error in try block")
# finally:
#     print("I am finally block i akways whether exception")



#==================================================================================

# mylist = [5,7,8,3,7,8,9,2,3]
# newlist = []

# for i in range(len(mylist)):
#     count = 0
#     key = mylist[i]

#     j=i+1
#     while j<len(mylist):
#         if key == mylist[j]:
#             newlist.append(key)
#         j = j+1
# print(len(newlist))


#=======================================================


# list = [7,3,9,2,8]
# list.sort()
# print(list)
# print(list[-2])


#=================================================================


# username =" "
# password =" "
# while username !="admin" or password !="admin":
#     username = input("Enter Username:-")
#     password = input("Enter Password:-")

#=======================================================


# name = "programming"
# vowel=['a','e','i','o','u']
# cons=0
# vow=0
# for i in name:
#     if i in vowel:
#         vow+= 1
#     else:
#         cons += 1
# print(vow,":vowels",cons,":consolent")

#===========================================================

# #write a function to remove all occurences of a given element from a list
# def remove_occurrences(lst, element):
#     return [item for item in lst if item != element]
# my_list = [1, 2, 3, 4, 2, 5]
# element_to_remove = 2

# result = remove_occurrences(my_list, element_to_remove)
# print(result)


#===================================================================  
                    #fILE HANDLING#

# f = open("myfile.txt", "w")
# print("File name: ", f.name)
# print("File mode: ", f.mode)
# print("readable: ", f.readable())
# print("writable: ", f.writable())
# print("file.closed: ", f.closed)
# f.close()
# print("file.closed: ", f.closed)

#===================================================================

# f  = open("myfile.txt", "a")
# f.write("\n kolhapur is smart city")
# f.close()
# print("file operation is done ")


#===================================================================

# f = open("myfile.txt", "a")
# f.write("\n kolhapur is smart city")
# f.close()
# print("file opration is done")

#===================================================================

# f = open("myfile.txt", "a")
# mylist = ["tejas", "aditya", "kolhapur"]
# f.writtelines(mylist)
# f.close()
# print("file operation is done")

#===================================================================

# f = open("myfile.txt", "a")
# f = open("myfile.txt", "r")
# print(f.read())
# f.close()   

#===================================================================

# with open("myfile.txt", "w") as f:
#     f.write("tejas\n")
#     f.write("aditya\n")
#     f.write("saniya\n")
#     print("File closed :", f.closed)
# print("File closed :", f.closed)

#===================================================================

# with open("myfile.txt", "r") as f:
#     content = f.read()
#     print(content)

#===================================================================


# f1= open("tejas.jpg", "rb")
# f2= open("aditya.jpg", "wb")
# data = f1.read()
# print ("new image is avilable with name:")

#===================================================================    

# import csv
# f = open("student.csv", "a", newline="")
# a = csv.writer(f)
# #a.writerow(["StudentID","ROLLNO","NAME","MOBILENO"])

# student_id = input("Enter Student ID:")
# ROLL_no = input("Enter Roll No:")   
# name = input("Enter Name:")
# MOBILE_no = input("Enter Mobile No:")
# print("student record is added")


#===================================================================

import csv
f = open ("newfile.csv","a",newline="")
a = csv.writer(f)
a.writerow(["rollno","name","mobileno","p1","p2","p3","total","percentage","email","result"])

rollno = int(input("Enter your roll no:"))
name= input("enter your name:")
mobileno= int(input("Enter your mobile no:"))
p1 = int(input("enter value of p1:"))
p2 = int(input("enter value of p2:"))
p3 = int(input("enter value of p3:"))

email = input("enter email:")
a.writerow(["rollno","name","mobileno","p1","p2","p3","total","percentage","email","result"])
print("student records has saved")

