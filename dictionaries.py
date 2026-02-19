#dictionary- collections of key-value pair
#it is mutable
#duplicate value is not allowing
dice={"model":'jaquar',"year":2020,"year":2024}
print(dice)
print(dice["year"])
print(dice.get("model"))
print(dice)
print(len(dice))
#another way to create a dictionary
dit= dict(brand="bmw",model="m340i",HP="380",year="2025")
print(dit)
dit["price"]="1crore"
print(dit)
car=([('brand',"bmw"),('quality',"high")])
print(car)
dice.update({'model':'BMW'})
print(dice)
#delete the specific item
dice.pop('model')
print(dice)
#delete the last item
print(dice.popitem())
print(dice)
#clear the entire dictionary without {}
pp1={'obj':'oj1','obj2':'oj2'}
pp1.clear()
print(pp1)
#del the entire dictionary with {} also
#pp={'obj':'oj1','obj2':'oj2'}
#pp.__delattr__('obj')
#print(pp)

t1={"tyre":"value1","tyre2":"value2","tyre3":"value3"}
t12=t1.copy()
print(t12)
t12["tyre"]="value5"
print(t12)
t12['tnt2']='devil'
print(t12)
print(t1)


