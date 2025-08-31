def printTable(n):
    # Print a table 
    n = int(input("Enter the number :"))
    for i in range(1, 11):
        print(n*i)

def evenornot():
    # print even number
    i=2
    while(i<=50):
        print(i)
        i+=2    


def Factorial():
    #factorial number
    n = int(input("Enter the number :"))
    ans = 1
    while(n>=1):
        ans *= n
        n-=1
    print(ans)


def Fibbonaci():
    # fibonnaci series
    t1,t2=0,1
    n = int(input("Enter the nth term :"))
    print("Fibbonnaci series",t1,t2,end="")
    for el in range(3,n+1):
        nextterm=t1+t2
        print(",",nextterm,end="")
        t1,t2=t2,nextterm

def reversestring():
    # reverse string
    a = str(input("Enter the string:"))
    rev=""
    i = len(a)-1
    while i>=0:
        rev+=a[i]
        i-=1
    print(rev)
    

def vowels():
    # vowels in string
    count = 0
    a = str(input("Enter the string:"))
    for il in a:
        if(il=='a' or il=='e' or il=='o' or il=='u' or il=='i' ):
            count+=1
    print(count)

def guessthenumber():
# guess the number
    n = 23
    num = int(input("Enter the number:"))
    while(n!=num):
    
        if(num>n):
            print("Enter the smaller number")
        elif(num<n):
            print("Enter the larger number")
        else:
            print("Invalid number")
        num = int(input("Enter the number:"))

    print("Congrats you got the value.")


def largest():
    # find largest number
    a =[1,2,3,4,5]
    max=0
    for i in a:
        if(max<i):
            max=i   
    print(max)

# prime number
# Function to check if a number is prime
def find_prime():
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True

    # Print prime numbers from 1 to 100
    for number in range(1, 101):
        if is_prime(number):
            print(number, end=" ")


print("Choose the function :")
print("1. To print table")
print("2. To print all Prime number from 1 to 100")
print("3. To give largest number in an list")
print("4. To find vowels in a string")
print("5. Guess the number game")
print("6. To reverse the string")
print("7. To find nth term in fibbonacci series")
print("8. To print all the even number from 1 to 50")
print("9. To find factorial")

a = int(input("Enter the number which one you want to perform :"))
if a==1:
    printTable()
elif a==2:
    find_prime()
elif a==3:
    largest()
elif a==4:
    vowels()
elif a==5:
    guessthenumber()
elif a==6:
    reversestring()
elif a==7:
    Fibbonaci()
elif a==8:
    evenornot()
elif a==9:
    Factorial()
else:
    print("Number you enter is not found ")
