#list
empty_list = []
nums = [1, 2, 3, 4, 5]
shopping_list = ['apple', 'kiwi', 'mango']
user_items = ['Abe', 100, True, []]#store multiple data types

print(len(empty_list))
print(len(nums))
print(len(shopping_list))
print(len(user_items))
print("###########################")

print(nums[0])#index of list always the first element is 0,
print(nums[-1]) # negative anything start from the back
print(nums[1:3]) #index to start from element 2 to 3rd element
print(user_items[2])
print(nums[-3:-4])
print(nums[:3])
print(nums[3:])
skills = ['Python', 'Power Bi']
empty_list.extend(skills)
empty_list.append('Sql')
empty_list.append('Tableau')

print(empty_list)

#tuples
print('============Tuples===========')
tupl1 = (1,) # can not be modifies that is append,
print(tupl1)
tupl2 = (1, "abe", 3)
print(tupl1,tupl2)

# tupl2[3].append('Quinn')
# print(tupl2)

values = [35, 74, 663, 89, 98]

def min_and_max(args):
    """ input: list or tuple
    return: tuple(int,int)
    """
    min = sorted(args)[0]
    max = sorted(args)[-1]
    return (min, max)
#tuple unpacking
min_value, max_value = min_and_max(values)
print(min_value)
print(max_value)

items = min_and_max(values)
print(items)
values_list = list(items)
print(values_list)

print(tuple(nums))

print(set(nums))

