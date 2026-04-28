# x = int(input("enter your value of x: "))
# match x:
#     case 0:
#         print("x is zero")
#     case 4:
#         print("x is four")

#     case _ if x != 20:
#         print("x is not 20")
#     case _ if x != 10:
#         print("x is not 10")
#     case _ :
#         print(x)
# name = "hridoy"
# for i in name:
#     print(i)
#     if i =="i":
#         print("this is special")
#     else:
#         print("not found")



# colors = ["red","yellow","blue","black"]
# for color in colors:
#     print(color)
#     for i in color:
#         print(i)

# for j in range(8,20):
#     print(j)


# name = input("enter you checter :")
# for i in name:
#     print(i)
#     if name =="hridoy":
#         print("this is special")
#     else:
#         print("not so special try another")



# i = 0
# while (i<=10):
#     i = int(input("enter your number: "))
#     print(i)
# print("ent the loop")

# count = int(input("enter your number: "))
# while count>0:
#     print(count)
#     count = count-1



# i = int(input("Enter yopur number :"))
# while(i<10):
#     i = int(input("Enter your number: "))
#     print(i)
# print(" End the loop")



# for i in range(12):
#     if i==10:
#         break
#     print("10 x",i+1,"=",10*(i+1))


#do while loop
# i = 0 
# while True:
#     print(i)
#     i = i +1
#     if(i%100==0):
#         break



#function
# def myCalculate(a,b):
#     myName = (a+b)/(a-b)
#     print(myName)   
# a = 5
# b = 2
# if (a>b):
#     print("Frist number is greater")
# else:
#     print("Second number is Greater or equal")     
# myCalculate(a,b)     
# c = 3
# d = 9
# if (c>d):
#     print("Firsr number is greater")
# else:
#     print("Second number is greater or equal")
# myCalculate(c,d)                                 





# def myCalculation(a,b):
#     myCal  = (a*b)
#     print(myCal)
# a = 2
# b = 3
# def isGreater(a,b):
#     if a>b:
#         print("Firsr number is greater ")
#     else:
#         print("Second number is greater or equal")

# isGreater(a,b)
# myCalculation(a,b)
# c = 10
# d = 20
# isGreater(c,d)
# myCalculation(c,d)


# def average(a=3,b=3):
#     print("The average is :",(a+b)/2)
# average(b=2)


# def name(fName ="MD IBNA",mName ="AL",lName ="Yas"):
#     print(fName,mName,lName)
  
# name()


# def average(*number):
#     sum = 0
#     for i in number:
#         sum = sum +i
#     print("The average number: ",sum/len(number))
# average(10,10,10)

# num = [10,20,30,40,50]
# n = len(num)
# index = 0
# while index<n:
#     print(num[index])
#     index = index + 1

# num = [10,20,30,40,50]
# sum = 0
# for i in num:
#     sum = sum +i
# print(sum)

#1+2+3...n
# n = int(input("Enter the last number: "))
# sum = 0
# for i in range(1,n+1,1):
#     sum = sum + i
# print(sum)


# n = int(input("Enter the last number: "))
# sum = 0 
# for i in range(1,n+1,1):
#     sum = sum + 1
# print(sum)


#list function
# marks = [2,4,5,6]
# print(marks)
# print(type(marks))
# print("length is : ",len(marks))
# print(marks[0:4])



# lst = [i for i in range(10)if i%3==1]
# print(lst)


# l = [11,45,33,54,2,2,4,5,6,7,8,]
# # print(l)
# # l.append(9)
# # print(l)
# # l.sort()
# # print(l)
# # l.sort(reverse=True)
# # print(l)
# # l.reverse()
# # print(l)
# # print(l.index(33))
# # print(l.count(2))

# # m = l.copy()
# # m[0]=0
# # print(l)

# # l.insert(0, 100)
# # print(l)

# m = [300,400]
# # l.extend(m)
# # print(l)
# k = l + m
# print(k)


#tupple
# tup = (1,3,4,5,6,"hridoy")
# print(type(tup),tup)
# print(tup)
# if 3 in tup:
#     print("yes")
# else:
#     print("No")


# tup2 = tup[1:4]
# print(tup2)

# tupples method
# tup = (1,4,5,6,7,87,463,)
# temp = list(tup)
# temp.append(494)
# tup = tuple(temp)
# print(tup)


# excercise 3 time clock alarm
# import time
# # timestamp = time.strftime('%H:%M:%S')
# # print("Your time is: ",timestamp)

# hour = int(time.strftime('%H'))
# hour = int(input("Enter your hour: "))
# print(hour)
# if (hour>=0 and hour<12):
#     print("Good morning !")
# elif (hour>=12 and hour<17):
#     print("Good afternoon")
# elif(hour>=17 and hour<=19):
#     print("Good Evening!")
# else:
#     print("Good night!")



# create a program capable of displaying questions to the user like kbc.
# use list data type to store the questions and their correct answers.
# displays the final amount the person is taking home after playing the game

# i =  0 #iterator
# while i <=10: #iteration
#     print(i)
#     i+=1

#print number 1 to 100
# i = 1
# while i<=100:
#     print(i)
#     i += 1

#print number 100 to 1
# i = 100
# while i>=1:
#     print(i)
#     i-=1

#print the multiplication table of a number n

# i = 1
# n = int(input("Enter your number which you want to multiply by: "))
# while i<=10:
#     print(n*i)
#     i += 1

#print the elements of the following list using loop

# lst = [1,4,9,16,25,36,49,64,81,100]
# idx = 0
# # while idx<len(lst): # iteration is going to the end id the lenth of list 
# #     print(lst[idx]) #lst[0], lst[1], lst[2]...
                    
# #                     # print each list of index for example first index start with zero and thought the first index number in the list is "1" is print 1 first and so on
# #     idx += 1

# heros = "Badman","Superman","Ironman","Spiderman"
# # in programing language when travel one by one element of dictionary, list or tuple it's call "Traverse"
# i = 0
# while i<len(heros):
#     print(heros[i])
#     i+= 1



# lst = ("Hridoy","Arafat","Saroar","Sagor")

# m = (10, 39, 39,58,29,200)

# i = 0 
# x = 58#int(input("Enter your name: "))
# while i <len(m):
#     if (m[i]==x):
#         print("Found!",i)
#         break
#     else:
#         print("Funding.....")
#     i += 1


# i = 0 
# while i <=10:
#     if (i%2==0 ):
#          i += 1
#          continue
#     print(i)  
#     i += 1 

# i = 0 
# while i <=10:
#     if (i%2!=0 ):
#          i += 1
#          continue
#     print(i)  
#     i += 1 


# using for loop 
# print the elemenet of following list using for loop

#search for a number x in this tuple using loop

# lst = [ 1, 4, 16, 25, 36, 49, 81, 100, 16]
# x = 16
# idx = 0 
# for i in lst:
#     if i ==x:
#       print(i, idx)
#       break
#     idx += 1

#solve this problem with range and for function
#print numbers from 1 to 100
#print numbers from  100 to 1
#print the multiplication table of a number m

# for i in range(1,101):
#     print(i)

# n = int(input("Enter your number :"))
# for i in range(1,11):
#     print(n*i)


#cheapter 6
# funcation & recursion
# a = int(input("Enter your number : "))
# b = int(input("Enter your num :"))

# def cal_sum():
#     sum = a + b
#     print(sum)
    
# cal_sum()

#loop againg practice

# i = 1 
# while i <=5:
#     print("hello")
#     i += 1
# print(i)


# n1 = int(input("Enter your first number: "))
# op =input("Enter your operator: ")
# n2 = int(input("Enter your second number :"))
# if(op == "+"):
#     print(n1+n2)
# elif(op =="-"):
#     print(n1-n2)
# elif(op == "*"):
#     print(n1*n2)
# elif (op =="%"):
#     print(n1/n2)
# else:
#     print("invalide calculation!")

# l = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# x = int(input("Enter your num: "))
# i = 0 
# while (i < len(l)):
#     if(l[i]==x):
#         print("Found at index: ", i)
#         break
#     i += 1

# i = 1
# while (i <= 20):
#     if(i%2!=0):
#         i += 1
#         continue
#     print(i)
#     i += 1


# i = 1 
# while (i <= 10):
#     print(i)
#     if(i == 5):
#         break

#     i += 1

# i = 0 
# herroes_Sarch = [ "Arafat", "Saroar ","Minhaj", "Hridoy"]
# x = input("Enter your Herroes: ")

# while (i < len(herroes_Sarch)):
#     if(herroes_Sarch[i] == x):
#         print("Found at index : ", i)
#     i += 1
# else:
#     print("Invalid keyword")


# list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]
# x = int(input("Enter your num: "))

# idx = 0
# for i in list:
#     if(i == x):
#         print("Found at index :",idx)
#     idx += 1



# n = 3
# i = 1
# while i < 11:
#     print(i*n)
#     i += 1



# n = 3
# for i in range(1, 11, 2):
#     print(i*n)

# n = 5
# mul = 1
# for i in range(1, n+1):
#     mul*= i
# print(mul)



# def check_addmission():
#     marks = int(input("Enter your marks: "))
#     if marks<40:
#         print("You Fail")
#         return
#     print("You pass,congratulation")
# check_addmission()



# def cofee_shop():
#     cofee_price = 50
#     print("Welcome to our cofee shop")
#     print(f"Price of one cup cofee: {cofee_price} TK")
#     customer_money = int(input("How much money You have: "))
#     if customer_money<cofee_price:
#         print("You don't have enugh money")
#         return "Order decline!"
#     change = customer_money - cofee_price
#     print("Process your cofeee....")
#     return f"Order success! Your change: {change}Tk"
# states = cofee_shop()
# print(states)




# n = 3
# i = 1
# while i <=10:
#     print("3 X",i ,"=",i*n)
#     i+= 1


# l = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# i = 0
# while (i<len(l)):
#     print(l[i])
#     i+= 1

# x = int(input("Enter your num: "))
# tup = (1, 4, 9, 16, 25, 36, 49, 64, 36, 81, 100)
# i = 0
# while (i <len(tup)):
#     if (tup[i]==x):
#         print("Found!")
#         break
#     else:
#         print("Finding...")
#         i+= 1

# print("End the loop")

# i = 1
# while i <= 5:
#     print(i)
#     if (i == 3):
#         break
#     i += 1

# i = 0
# while i <= 5:
#     if (i==3):
#         i += 1
#         continue
#     print(i)
#     i += 1
# idx = 0
# x = 49
# l = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 49]
# for nums in l:
#     if(nums == x):
#         print("Found! at index: ",idx)
#         break
#     idx += 1
    
# else:
#     print("Finding....")


# seq = range(5)
 
# for i in seq:
#     print(i)


# for i in range(10):
#     print(i)
# n = int(input("Enter your number:" ))
# for el in range(1,11):
#     print(el*n)

# n = 5
# sum =  1
# i = 1 
# while (i <= n):
#     sum *= i
#     i += 1
# print(sum)



# n = 5
# fact = 1

# for i in range(1, n+1):
#     fact *=i

# print(fact)



#FILE I/O in Python
# RAM is volatil

f = open("demo.txt","r")
data = f.read()
print(data)
f.close()

























