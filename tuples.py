#collection of items-indexed,ordered and immutable
#it allows duplicate values
vrt=("vhfhf",)# ,(comma)- is important python to recognize the tuple
print(vrt)
kjn=tuple(("uhiuh","ijwihiw","iuhciuhi"))
print(kjn)
#add or update value in tuple- tuple doesn't support insert or update so we can convert tuple to list
temp=list(kjn)
print(temp)
temp.append("ppppp")
temp.remove("uhiuh")
kjn=tuple(temp)
print(kjn)
item1=("data","structure","syllabus")
it1,it2,it3=item1
print(it3)
it1,*it2=item1
print(it2)
