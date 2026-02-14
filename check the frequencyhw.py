# test dictionary
test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

# print the dictionary
print("Test Dictionary:", test_dict)

# ask user for value
check_value = int(input("Enter the value to check frequency: "))

# find frequency
frequency = list(test_dict.values()).count(check_value)

# print result
print("The frequency of", check_value, "is:", frequency)
