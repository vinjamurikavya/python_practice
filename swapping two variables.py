a=5
b=6
c=a#it stores the value of a in c
a=b
b=c
print("a:",a)
print("b:",b)

a=2
b=4
a=a+b#it stores the sum of a and b in a
b=a-b#it stores the value of a-b in b
a=a-b#it stores the value of a-b in a
print("a:",a)
print("b:",b)

a=3
b=5
a=a^b#its a xor operation
b=a^b
a=a^b
print("a:",a)
print("b:",b)

a=10
b=20
a,b=b,a
print("a:",a)
print("b:",b)

str1="hello"
str2="python"
str1,str2=str2,str1
print("str1:",str1)
print("str2:",str2)