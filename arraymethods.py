from array import *
# my_array = array('i',[1,2,-3,4])
# # for i in my_array:
# #     print(i)
# # c =[2,3,4,5]
# # my_array.fromlist(c)
# # print(my_array)
# print(my_array.buffer_info())

print("Go through all the method of Arrays")


def append(my_array):
    n = int(input("Enter the number which you want to append:"))
    my_array.append(n)

def insert(my_array):
    n = int(input("Enter the value you want to insert:"))
    i = int(input("Enter the position of array based(index 0)"))
    my_array.insert(n,i)

def extend(my_array):
    my_extend_array = array('i',[7,8,9,0])
    my_array.extend(my_extend_array)

def fromlist(my_array):
    c = [12,13,14]
    my_array.fromlist(c)

def remove(my_array):
    c = int(input("Enter the element which you want to remove"))
    my_array.remove(c)

def popel(my_array):
    my_array.pop()

def index(my_array):
    c = int(input("Enter the element which you want an index number"))
    my_array.index(c)

def reverse(my_array):
    my_array.reverse()

def bufferinfo(my_array):
    my_array.buffer_info()

def count(my_array):
    c = int(input("Enter the element which you want to see the counts"))
    my_array.count()

def tostring():
    my_char_array = array('c',['g','e','e','k','s'])
    print(my_char_array.tostring())

def tolist(my_array):
    my_array.tolist()

def strappend():
     my_char_array = array('c',['g','e','e','k','s'])
     c = str(input("Enter the string value to append:"))
     my_char_array.fromstring(c)
     print(my_char_array)


print("Choose the function :")
print("1. To append any integer value")
print("2. To insert value in a array")
print("3. To extend python array")
print("4. To add items from list")
print("5. Remove any array element")
print("6. To reverse the array")
print("7. To remove last element of array")
print("8. To print index number of any value")
print("9. To print address and number of element")
print("To check the occurence of an element")
print("Convert array into string")
print("Convert array into list")
print("Append a string to char array")

my_array = array('i',[1,2,-3,4])
a = int(input("Enter the number which one you want to perform :"))
if a==1:
    append(my_array)
elif a==2:
    insert()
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