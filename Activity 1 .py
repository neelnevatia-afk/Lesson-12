text=input("Enter a text: ")
t= input("Enter a character from that text: ")
count=0
for char in text:
    if char==t:
        count+=1
print("The character",t,"appears",count,"times in the text.")