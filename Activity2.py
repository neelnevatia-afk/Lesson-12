upperlimit=int(input("Enter the upper limit: "))
lowerlimit=int(input("Enter the lower limit: "))
for I in range(lowerlimit, upperlimit+1):
    for j in range(2, I):
        if I%j==0:
            break
    else:
        print(I)