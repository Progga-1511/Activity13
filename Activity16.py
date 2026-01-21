'''i=1
while i<=5:
    j=1
    while j<=10:
        print(j, end=" ")
        j=j+1
    print()
    i=i+1

for i in range(1, 5):

    for j in range(1, 11):
        print(j, end=" ")

    print()

string=input("Enter your word: ")
char=input("Enter your character: ")
i=0
count=0
while(i<len(string)):
    if (string[i]==char):
        count=count+1
    i=i+1
print("The character ", char, " has occured ", count, " times.")

lower=int(input("Enter a lower range: "))
upper=int(input("Enter a upper range: "))
print("The prime number between ", lower, " and", upper, " are: ")
for num in range(lower, upper+1):
    if num>1:
        for i in range(2, num):
            if (num%i)==0:
                break
        else:
            print(num)'''

num=input("Enter a number: ")
length=len(num)
if length%2==1:
    middle=int(num[length//2])
    product=middle
else:
    middle1=int(num[length//2-1])
    middle2=int(num[length//2])
    product=middle1*middle2
    print("Product of 2 middle value: ",product)
