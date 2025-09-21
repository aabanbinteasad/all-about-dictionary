test_dict = {"codingal" : 2, "is" : 2, "best" : 2, "for" : 1, "programming" : 2}

print("\n The original dictionary is : " + str(test_dict))

K = 2

res = 0
for key in test_dict:
    if test_dict[key] == K:
        res = res + 1

print("\n The frequency of K is:" + str(res))