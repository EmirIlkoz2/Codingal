test = {"codingal" : 2, "is" : 2, "best" : 3, "for" : 2, "coding" : 1}
print("The original dictionary is:", str(test))
f = int(input("What the value you want to check for its frequency: "))
result = 0
for key in test:
    if test[key] == f:
        result = result + 1
print("Frequency is =", result)