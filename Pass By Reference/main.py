def same_list(list):
    return list

my_list = ["X"]

same_list(my_list)

print(my_list)

# Re assignment

def set_list(list):
    list = ["A"]
    return list
my_list = ["X"]
set_list(my_list)
print(my_list)

#? In place modification

def add(list):
    list.append("B")
    return list
my_list = ["X"]
add(my_list)
print(my_list)

# Mutating a list in a function

def fun(lst):
    lst.append(4)
    print("Inside Function: ", lst)
a = [1,2,3]
fun(a)
print("Outside Function: ", a)