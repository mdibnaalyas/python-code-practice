# #forward loop
# count = 1
# while count <= 10:
#     print("Hridoy", count)
#     count += 1
# print(count)

# #revers loop
# i = 10
# while i >= 1:
#     print(i)
#     i -= 1

#practice questions
# 1.print numbers from 1 to 100

# i = 1
# while i <= 100:
#     print(i)
#     i += 1

# #2. print numbers from 100 to 1
# i = 100
# while i >= 1:
#     print(i)
#     i -= 1

#3. print the nultiplication table of a number n
# i = 1 
# n = 5
# while i <= 10:
#     print("5 x",i,"=",n*i,)
#     i += 1



#4. print the elements of the following list using a loop
# list= [1, 4, 9, 25, 36, 49, 64, 81, 100]

# l = [1, 4, 9, 25, 36, 49, 64, 81, 100]
# i = 0
# while i < len(l):
#     print(l[i]) #l[0], l[1], l[2]......
#     i += 1

# sarch for a number x in this tupple using a loop
# nums = (1, 4, 9, 25, 36, 49, 64, 81, 100)
# i = 0
# x = 25
# while i < len(nums):
#     if(nums[i]==x):
#         print("Found",i)
#         break
#     else:
#         print("Founding...")
#     i += 1


# Break & Continue statement
#Break
# i = 0 
# while i <= 5:
#     if (i==3):
#         break
#     print(i)
#     i += 1

# Continue
# i = 0 
# while i<=5:
#     if (i==3):
#         i += 1
#         continue
#     print(i)
#     i += 1

# loop are used for sequential traversal,for traversing list,stirng, tuples etc
# nums = [1, 2, 3, 4, 5]
# for val in nums:
#     print(val)


# str = "Hridoy"
# for i in str:
#     if (i == 'o'):
#         print("Found")
#         break
#     print(i)
# else:#optional else
#     print("End")

#print the element of the following list using a loop
# [1, 4, 9, 25, 36, 49, 64, 81, 100]

# l = [1, 4, 9, 25, 36, 49, 64, 81, 100]
# for i in l:
#     print(i)
#sarch for a number x in this tuple using loop
l = [1, 4, 9, 25, 36, 49, 64, 81, 100, 25]
x = 25
idx = 0
for i in l:
    if i == x:
        print("Found at idx ",idx)
        break
    idx += 1
else:
    print("End")