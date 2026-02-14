# Initialize dictionary
test_dict = {'Codingal' : 2, 'is': 1, 'best': 1, 'platform': 1}
# printing original dictionary
print("The original dictionary is : " + str(test_dict))

#Initialize value
K = 2

# using loop
# selective key values in dictionary
res = 0
for key in test_dict:
    if test_dict[key] == K:
        res += 1
 
# printing result
print("The frequency of K is : " + str(res))