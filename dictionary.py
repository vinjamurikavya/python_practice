data={1:'kavya',2:'python',3:'vinjamuri'}
print(data)
data[3]
print(data[3])
#data[4]
#print(data[4])key4 is not present in dictionary
data.get(1)
print(data.get(1))
data.get(1,'not found')
print(data.get(1,'not found'))
print(data.get(4,'not found'))
student={'name':'kavya','age':20,'course':'python'}
print(student)
student['branch']='cse'
print(student)
print(student.keys())
print(student.values())
print(student.items())
student['college']='JNTUH'
print(student)
student['age']=21
print(student)
student.pop('course')
print(student)
student.popitem()
print(student)
del student['age']
print(student)
new_student=student.copy()
print(new_student)
student.clear()
print(student)
laptop={'brand':'asus','model':'vivobook','price':55000,'color':'silver'}
print(laptop)
print(laptop['brand'])
laptop['price']=60000
laptop['ram']=16
laptop.pop('color')
print(laptop)