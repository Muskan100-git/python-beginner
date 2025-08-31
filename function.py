
def RightTraingle(n):
    for i in range(1,n+1):
        for j in range(n,0,-1):
            if(j>i):
                print(" ",end=" ")
            else:
                print("*",end=" ")
        print("")

def LeftTraingle(n):
    for i in range(1,n+1):
        for j in range(i):
            print("*",end=" ")
        print("")

def UpwardArrow(n):
    for i in range(1,n+1):
        print(" "*(n-i),end="")
        print("*"*(2*i-1))

def DownwardArrow(n):
    for j in range(n-1,0,-1):
        a = n-j
        b = 2*j-1
        print(" "*a+"*"*b)

# def LeftArrow(n):
#     for i in range(1,n+1):
#         for j in range(i):
#             print("*",end=" ")
#         print("")
#     for m in range(n,0):
#         for k in range(m):
#             print("*",end=" ")
#         print("")


def leftArrow(n):
    m = n//2
    for i in range(m+1):
        print(" "*(m-i)+"*"*(i+1))
    for j in range(m):
        print(" "*(j+1)+"*"*(m-j))    

def RightArrow(n):
    m =n//2
    for i in range(m+1):
        print("*"*(i+1))
    for j in range(m):
        print("*"*(m-j))


RightArrow(9)