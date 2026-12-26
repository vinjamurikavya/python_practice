num=5
print(num)
id(num)
print(id(num))
name='kavya'
print(name)
print(id(name))
a=10
b=a
print(a)
print(b)
print(id(a))
print(id(b))#both a and b values are same so both have same id
print(id(10))
k=10
print(id(k))#k also has same id because it has same value as a and b
a=9
print(id(a))#now a has differebt value so it has different id
print(id(b))
k=9
print(id(k))#k also has same id as a because it has same value as a
PI=3.14
print(PI)#constant variable
type(PI)
print(type(PI))
num=9
print(type(num))
name='kavya'
print(type(name))
name1='kavya'
print(id(name))
print(id(name1))#both strings has same id
a='my fav color is black'
b='my fav color is black'
print(id(a))
print(id(b))
g='python is a high level language'
h='python is a high level language'
print(id(g)==id(h))