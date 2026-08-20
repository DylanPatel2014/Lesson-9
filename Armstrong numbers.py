n=int(input("Please write a number. "))
sum=0
temp=n
while temp>0:
     digit=temp%10
     sum+=digit**3
     temp//=10
if n==sum:
     print("It is an armstrong number.")
else:
     print("It is not an armstrong number.")