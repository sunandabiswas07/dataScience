#Write a python program that accepts a positive interger from the user and performs the following tasks
#print all the numbers from 1 to that number
#calculate the sum of all numbers in that range 
#even and odd numbers in that range
#display the final sum, even count, and odd count.



x = int(input()) 
ec= 0 #count of even numbers
oc=0 #count of odd numbers
sum=0
if x <0:
    print("Invalid input") #ensures the number will not be a negative number

while(x>=1):
    
    print(x, end=",")
    if(x%2==0):
        ec+= 1
    else:
        oc+=1
    sum += x

    x= x-1

print(x)
print(sum)
print(ec)
print(oc)