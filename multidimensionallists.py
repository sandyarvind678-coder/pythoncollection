#multidimensional lists
#list allow duplicate values
mylist=[[1,3,5,7],"let's check it",[4.145,5,555]]
print(mylist[0][2])
#adding elements to a list
#append method
List=[1,2,3,4,5]
List.append(6)
print(List)
List.append([7,8,9,10])
print(List)
#insert methods
List.insert(3,'12')
print(List)
#extend methods
newlist=[11,12,13,14,15]
List.extend(newlist)
print(List)
#split methods
data="I am devil"
data=data.split()
print(data)
#value changing concepts
dt1=["hii","datavalue","jfhjd"]
dt1[0:1]="value","value1","value2"
print(dt1)
#remove method- remove the specific item
dt1.remove("value")
print(dt1)
#pop -remove the specific item and store that item--
dt1.pop()
print(dt1)
#del- delete the entire list
del dt1
#clear- clear the list without []
dt2=[1,2,3,4,5,5,5]
print(dt2)
dt2.clear()
print(dt2)

value=["Hii","hii","Hello"]

#list comprehension this line will do the loop functionality instead of doing loops
value1=[v for v in value if "H" in v]
print(value1)
for v in value:
    if "H" in v:
        value1.append(v)


print(value1)

