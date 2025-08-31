# Right traingle
# for i in range(5):
    # for a in range(i):
    #     print("*",end=" ") 
    # print("\n") 


    # print("*"*i)


# left traingle
# for i in range(1,6):
#     for j in range(5,0,-1):
#         if(j>i):
#             print(" ",end=" ")
#         else:
#             print("*",end=" ")
#     print("")


# inverted traingle
# n = int(input("Enter the number:"))
# for i in range(n+1,0,-1):
#     for j in range(i-1):
#         print("*",end=" ")
#     print("")

n = int(input("Number:"))
for i in range(1,n+1):
#     # for j in range(n-1,0,-1):
#     #     print(" ",end=" ")
#     # for k in range(1,i):
#     #     print("*",end=" ")
#     # print("")
    print(" "*(n-i),end="")
    print("*"*(2*i-1))
# for j in range(n//2+1):
#     print("*"*(n*2-j))
#     print(" "*(j),end="")

for j in range(n-1,0,-1):
    a = n-j
    b = 2*j-1
    print(" "*a+"*"*b)
    