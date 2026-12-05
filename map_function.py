#map(function,sequence) -> Used to apply a funtion in a sequence
def add_2(x):
    x += 2
    return x
list1 = [1,2,3,4,5]
new_list = list(map(add_2,list1))
print("Original list:",list1)
print("New list:",new_list)