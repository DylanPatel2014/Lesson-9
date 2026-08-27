num=int(input("Please input any number. "))
sum=0
while num>1:
    num=num//10
    sum=sum+1
print("Your number has",sum,"digits.")