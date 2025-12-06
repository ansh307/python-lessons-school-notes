my_dict = {'name':'RAM', 'age': 26}

# Output: RAM
print(my_dict['name'])
print(my_dict.get('name'))
# Output: 26
print(my_dict.get('age'))
print(my_dict['age'])
print(my_dict)
# Trying to access keys which doesn't exist throws error
print (my_dict.get('address'))
