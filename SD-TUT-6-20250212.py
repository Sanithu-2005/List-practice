Excercise 1
list_a = ['abc' , 100, 3.14, 'def' ]
print(list_a[0])
print(list_a[1:4])
list_a.insert(2,"35")
print(list_a)
list_a.append(90)
print(list_a)

Excercise 2
list = ["how", "why", "however", "where", "never"]
for i in range(len(list)):
    print("**")

list = ["how", "why", "however", "where", "never"]
for i in list:
    print(i[:2])

list = ["how", "why", "however", "where", "never"]
for i in list:
    print(i[:2],i)

Excercise 3
list_b = ["Orange", [10, 20, 30], [5, 15, 25]]
print(list_b [1][1])

Excercise 4
tel = {'Andrea': 1234, 'Roy': 5678}
tel['Ivan'] = 3483
print(tel)

print(tel['Andrea'])

print(tel.keys())

tel['Ivan'] = 4422
print(tel)

print(tel.get('Roy'))
It will print 5678

print(tel.values())

print('Andrea' in tel)

