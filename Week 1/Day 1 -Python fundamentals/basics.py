# string
print("onkar shinde")
# variables 
a = 30
b = 20
c = a + b 
print(c)

# for loop 
for i in range(1,10):
    print(i , end =" ")
print() 
# while loop 

count = 1
while count < 10:
    print(count, end=" ")
    count += 1
print()

count = 10
while count > 0:
    print(count , end = " ")
    count -= 1
print()

# functions 

def s(name):
    print(f'{name} is a good student.')

s("onkar")

# list 

thislist = ["apple", "banana", "cherry", "apple", "cherry"]

thislist.append("mango")

print(thislist)

print(len(thislist))
thislist.pop()
print(thislist)

list1 = ["abc", 34, True, 40, "male"]
print(type(list1))

print(list1[1])
print(thislist[2:4])
print(thislist[:4])


for fruit in range(len(thislist)):
    print(fruit   , end = " ")

print()
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

# list comprehension 
for x in fruits:
  if "a" in x:
    newlist.append(x)

print(newlist)