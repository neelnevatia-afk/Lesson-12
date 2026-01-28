n=int(input("Enter a number: "))
numlen=len(str(n))
midnum=numlen//2
count=0
temp=n
while temp>0:
    digit=temp%10
    if numlen%2==0 and (count==midnum or count==midnum-1):
        firstnum=digit
        print(digit)
    elif numlen%2!=0 and count==midnum: 
        firstnum=digit
        print(digit)
    temp//=10 
    count+=1 
    Secondnum=temp%10
    break
midproduct=firstnum*Secondnum
print("The product of middle digit(s) is:",midproduct)
